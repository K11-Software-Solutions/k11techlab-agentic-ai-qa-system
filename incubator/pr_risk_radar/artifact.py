from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .models import EvaluationResult, PullRequestContext

_ARTIFACT_SCHEMA = "pr-risk-radar-artifact/v1"


def emit_artifact(
    *,
    repository: str,
    pr_number: int,
    context: PullRequestContext,
    evaluation: EvaluationResult,
    run_meta: dict[str, Any],
    output_dir: str | Path = "artifacts/pr-risk-radar",
) -> Path:
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    context_hash = _context_hash(context)
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    safe_repo = repository.replace("/", "-") or "unknown-repo"
    artifact_path = out_dir / f"{safe_repo}-pr{pr_number}-{ts}.json"

    payload = {
        "schema": _ARTIFACT_SCHEMA,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "repository": repository,
        "pr_number": pr_number,
        "context_hash": context_hash,
        "score": evaluation.score,
        "decision": evaluation.decision.model_dump(),
        "score_trace": evaluation.score_trace.model_dump(),
        "detected_factors": [
            {
                "name": r.name,
                "confidence": r.confidence,
                "evidence_paths": r.evidence_paths,
                "explanation": r.explanation,
            }
            for r in evaluation.rules
            if r.triggered
        ],
        "run_metadata": run_meta,
    }

    artifact_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return artifact_path


def _context_hash(context: PullRequestContext) -> str:
    normalized = {
        "title": context.title,
        "body": context.body,
        "changed_files": sorted(context.changed_files),
        "patches": context.patches,
        "changed_file_count": context.changed_file_count,
        "lines_changed": context.lines_changed,
    }
    raw = json.dumps(normalized, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()
