from __future__ import annotations

import hashlib
import hmac
import logging
import os
from typing import Any

from starlette.applications import Starlette
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from .artifact import emit_artifact
from .config import load_policy, policy_path
from .github_publish import GitHubPublisher
from .models import PullRequestContext
from .observability import MetricsStore, build_run_key, elapsed_ms, start_timer
from .render import render_pr_comment
from .scoring import evaluate_pull_request, run_metadata
from .security import redact_text, sanitize_log_dict

logger = logging.getLogger("incubator.pr_risk_radar")
metrics_store = MetricsStore()

async def health(_: Request) -> JSONResponse:
    policy = load_policy()
    return JSONResponse(
        {
            "status": "ok",
            "service": "pr-risk-radar",
            "version": "0.1.0",
            "policy": {
                "path": str(policy_path()),
                "name": policy.get("name", "unknown"),
                "version": policy.get("version", "unknown"),
            },
        },
        status_code=200,
    )

async def github_webhook(
    request: Request,
):
    started_at = start_timer()
    x_github_event = request.headers.get("x-github-event", "")
    x_hub_signature_256 = request.headers.get("x-hub-signature-256", "")
    body = await request.body()
    _verify_signature_if_configured(body, x_hub_signature_256)

    if x_github_event != "pull_request":
        return JSONResponse({"status": "ignored", "event": x_github_event})

    payload = await request.json()
    action = payload.get("action")
    if action not in {"opened", "synchronize", "reopened"}:
        return JSONResponse({"status": "ignored", "action": action})

    repository = payload.get("repository", {}).get("full_name", "")
    pr_number = payload.get("pull_request", {}).get("number", 0)
    head_sha = str(payload.get("pull_request", {}).get("head", {}).get("sha", "")).strip()
    run_key = build_run_key(repository, int(pr_number), head_sha)
    logger.info(
        "pr_risk_radar.webhook.received %s",
        sanitize_log_dict(
            {
                "repository": repository,
                "pr_number": pr_number,
                "action": action,
                "run_key": run_key,
            }
        ),
    )

    context = _extract_context(payload)
    evaluation = evaluate_pull_request(context)
    metadata = run_metadata()
    artifact_path = emit_artifact(
        repository=repository,
        pr_number=pr_number,
        context=context,
        evaluation=evaluation,
        run_meta=metadata,
        output_dir=os.getenv("PR_RISK_RADAR_ARTIFACT_DIR", "artifacts/pr-risk-radar"),
    )

    publish_result = {
        "enabled": _publish_enabled(),
        "comment_url": None,
        "check_run_url": None,
        "error": None,
    }
    if publish_result["enabled"]:
        try:
            token = os.getenv("GITHUB_TOKEN", "")
            if not token:
                raise ValueError("GITHUB_TOKEN is required when publishing is enabled")
            if not head_sha:
                raise ValueError("pull_request.head.sha is required for check run creation")

            publisher = GitHubPublisher(token=token)
            comment_body = render_pr_comment(evaluation)
            details_url = _details_url(pr_number)
            published = await publisher.publish(
                repository=repository,
                pr_number=pr_number,
                head_sha=head_sha,
                comment_body=comment_body,
                action=evaluation.decision.action,
                details_url=details_url,
            )
            publish_result["comment_url"] = published.comment_url
            publish_result["check_run_url"] = published.check_run_url
        except Exception as exc:
            publish_result["error"] = redact_text(str(exc))

    latency_ms = round(elapsed_ms(started_at), 2)
    metrics_store.record(evaluation.decision.action, latency_ms)
    logger.info(
        "pr_risk_radar.webhook.processed %s",
        sanitize_log_dict(
            {
                "repository": repository,
                "pr_number": pr_number,
                "run_key": run_key,
                "score": evaluation.score,
                "action": evaluation.decision.action,
                "latency_ms": latency_ms,
            }
        ),
    )

    return JSONResponse(
        {
            "status": "processed",
            "metadata": {
                **metadata,
                "run_key": run_key,
                "latency_ms": latency_ms,
            },
            "repository": repository,
            "pr_number": pr_number,
            "score": evaluation.score,
            "decision": evaluation.decision.model_dump(),
            "score_trace": evaluation.score_trace.model_dump(),
            "rules": [r.model_dump() for r in evaluation.rules],
            "artifact": {
                "path": str(artifact_path),
            },
            "metrics": metrics_store.snapshot(),
            "publish": publish_result,
        },
        status_code=202,
    )


def _verify_signature_if_configured(body: bytes, signature: str) -> None:
    secret = os.getenv("GITHUB_WEBHOOK_SECRET", "")
    if not secret:
        return
    if not signature.startswith("sha256="):
        raise HTTPException(status_code=401, detail="Missing signature")

    expected = "sha256=" + hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")


def _extract_context(payload: dict[str, Any]) -> PullRequestContext:
    pr = payload.get("pull_request", {})
    files = payload.get("files", [])

    changed_files: list[str] = []
    patches: list[str] = []
    lines_changed = 0

    for file_item in files:
        filename = str(file_item.get("filename", "")).strip()
        if filename:
            changed_files.append(filename)

        patch = str(file_item.get("patch", ""))
        if patch:
            patches.append(patch)
            lines_changed += sum(1 for line in patch.splitlines() if line.startswith("+") or line.startswith("-"))

    if not changed_files:
        changed_files = [str(x) for x in payload.get("changed_files", []) if str(x).strip()]

    if not lines_changed:
        lines_changed = int(pr.get("additions", 0)) + int(pr.get("deletions", 0))

    changed_file_count = int(pr.get("changed_files", len(changed_files) or 0))

    return PullRequestContext(
        title=str(pr.get("title", "")),
        body=str(pr.get("body", "")),
        changed_files=sorted(set(changed_files)),
        patches=patches,
        changed_file_count=changed_file_count,
        lines_changed=lines_changed,
    )


def _publish_enabled() -> bool:
    raw = os.getenv("PR_RISK_RADAR_PUBLISH_TO_GITHUB", "false").strip().lower()
    return raw in {"1", "true", "yes", "on"}


def _details_url(pr_number: int) -> str | None:
    base = os.getenv("PR_RISK_RADAR_DETAILS_URL_BASE", "").strip().rstrip("/")
    if not base:
        return None
    return f"{base}/pr/{pr_number}"


app = Starlette(
    routes=[
        Route("/health", health, methods=["GET"]),
        Route("/webhook/github", github_webhook, methods=["POST"]),
    ]
)
