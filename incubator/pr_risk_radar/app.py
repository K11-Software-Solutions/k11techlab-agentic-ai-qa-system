from __future__ import annotations

import hashlib
import hmac
import os
from typing import Any

from starlette.applications import Starlette
from starlette.exceptions import HTTPException
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route

from .config import load_policy, policy_path
from .models import PullRequestContext
from .scoring import evaluate_pull_request, run_metadata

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

    context = _extract_context(payload)
    evaluation = evaluate_pull_request(context)

    return JSONResponse(
        {
            "status": "processed",
            "metadata": run_metadata(),
            "repository": payload.get("repository", {}).get("full_name", ""),
            "pr_number": payload.get("pull_request", {}).get("number", 0),
            "score": evaluation.score,
            "decision": evaluation.decision.model_dump(),
            "score_trace": evaluation.score_trace.model_dump(),
            "rules": [r.model_dump() for r in evaluation.rules],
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


app = Starlette(
    routes=[
        Route("/health", health, methods=["GET"]),
        Route("/webhook/github", github_webhook, methods=["POST"]),
    ]
)
