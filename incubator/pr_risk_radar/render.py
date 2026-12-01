from __future__ import annotations

from .models import EvaluationResult

_COMMENT_MARKER = "<!-- pr-risk-radar -->"


def render_pr_comment(evaluation: EvaluationResult) -> str:
    triggered = [r for r in evaluation.rules if r.triggered]
    top = sorted(triggered, key=lambda x: x.confidence, reverse=True)[:5]

    lines = [
        _COMMENT_MARKER,
        "## PR Risk Radar Result",
        "",
        f"- Score: **{evaluation.score:.2f}**",
        f"- Band: **{evaluation.decision.band}**",
        f"- Action: **{evaluation.decision.action}**",
    ]

    if evaluation.decision.require_human_approval:
        reviewers = ", ".join(evaluation.decision.required_reviewers) or "required reviewers not configured"
        lines.append(f"- Human approval: **required** ({reviewers})")

    lines.extend([
        "",
        "### Top Risk Factors",
    ])

    if not top:
        lines.append("- No high-confidence risk factors triggered.")
    else:
        for item in top:
            evidence = ", ".join(item.evidence_paths[:3]) if item.evidence_paths else "pattern-only signal"
            lines.append(f"- **{item.name}** ({item.confidence:.2f}): {item.explanation} Evidence: {evidence}")

    lines.extend(
        [
            "",
            "### Score Trace",
            f"- Weighted sum: {evaluation.score_trace.weighted_sum:.4f}",
            f"- Adjustments: {evaluation.score_trace.adjustment_sum:.4f}",
            f"- Raw score: {evaluation.score_trace.raw_score:.4f}",
            f"- Normalized score: {evaluation.score_trace.normalized_score:.4f}",
        ]
    )

    return "\n".join(lines)


def marker() -> str:
    return _COMMENT_MARKER
