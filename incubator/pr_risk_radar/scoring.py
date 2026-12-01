from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from .config import load_policy
from .models import Decision, EvaluationResult, PullRequestContext, ScoreTrace
from .rules import evaluate_rules


def evaluate_pull_request(context: PullRequestContext, policy: dict[str, Any] | None = None) -> EvaluationResult:
    policy_data = policy or load_policy()
    rules = evaluate_rules(context)

    weights = policy_data.get("rules", {})
    weighted_sum = 0.0
    for rule in rules:
        if not rule.triggered:
            continue
        rule_cfg = weights.get(rule.name, {})
        if not rule_cfg.get("enabled", True):
            continue
        weighted_sum += float(rule_cfg.get("weight", 0.0)) * rule.confidence

    adjustment_sum = _calculate_adjustments(context, policy_data)
    raw_score = weighted_sum + adjustment_sum
    max_score = float(policy_data.get("scoring", {}).get("max_score", 1.0))
    normalized_score = min(max(raw_score, 0.0), max_score)
    band_name, action = _resolve_band_and_action(normalized_score, policy_data)

    require_human = band_name in set(policy_data.get("policy", {}).get("require_human_approval_on", []))
    reviewers = list(policy_data.get("policy", {}).get("required_reviewers", [])) if require_human else []

    return EvaluationResult(
        score=normalized_score,
        decision=Decision(
            band=band_name,
            action=action,
            require_human_approval=require_human,
            required_reviewers=reviewers,
        ),
        score_trace=ScoreTrace(
            weighted_sum=round(weighted_sum, 4),
            adjustment_sum=round(adjustment_sum, 4),
            raw_score=round(raw_score, 4),
            normalized_score=round(normalized_score, 4),
        ),
        rules=rules,
    )


def run_metadata() -> dict[str, str]:
    return {
        "service": "pr-risk-radar",
        "version": "0.1.0",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }


def _calculate_adjustments(context: PullRequestContext, policy_data: dict[str, Any]) -> float:
    total = 0.0
    adjustments = policy_data.get("adjustments", {})

    file_count_adj = adjustments.get("file_count_large_pr", {})
    if file_count_adj.get("enabled", False):
        threshold = int(file_count_adj.get("condition", {}).get("changed_files_gte", 10**9))
        if context.changed_file_count >= threshold:
            total += float(file_count_adj.get("add_score", 0.0))

    patch_size_adj = adjustments.get("patch_size_large_pr", {})
    if patch_size_adj.get("enabled", False):
        threshold = int(patch_size_adj.get("condition", {}).get("lines_changed_gte", 10**9))
        if context.lines_changed >= threshold:
            total += float(patch_size_adj.get("add_score", 0.0))

    return total


def _resolve_band_and_action(score: float, policy_data: dict[str, Any]) -> tuple[str, str]:
    for band_name, band in policy_data.get("bands", {}).items():
        band_min = float(band.get("min", 0.0))
        band_max = float(band.get("max", 1.0))
        if band_min <= score <= band_max:
            return band_name, str(band.get("action", "warning"))

    # Fail-safe fallback uses policy fail_open=false semantics by returning block.
    return "critical", "block"
