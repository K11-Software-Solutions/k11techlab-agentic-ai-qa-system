from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .artifact import emit_artifact
from .models import PullRequestContext
from .scoring import evaluate_pull_request, run_metadata


def replay_payload(payload: dict[str, Any], output_dir: str) -> dict[str, Any]:
    repository = str(payload.get("repository", {}).get("full_name", "unknown/repo"))
    pr = payload.get("pull_request", {})
    pr_number = int(pr.get("number", 0))

    context = _extract_context(payload)
    evaluation = evaluate_pull_request(context)
    artifact_path = emit_artifact(
        repository=repository,
        pr_number=pr_number,
        context=context,
        evaluation=evaluation,
        run_meta=run_metadata(),
        output_dir=output_dir,
    )

    return {
        "repository": repository,
        "pr_number": pr_number,
        "score": evaluation.score,
        "band": evaluation.decision.band,
        "action": evaluation.decision.action,
        "artifact": str(artifact_path),
    }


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


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Replay a saved PR payload through PR Risk Radar scoring")
    parser.add_argument("--input", required=True, help="Path to saved webhook payload JSON")
    parser.add_argument("--output-dir", default="artifacts/pr-risk-radar", help="Artifact output directory")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    result = replay_payload(payload, output_dir=args.output_dir)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
