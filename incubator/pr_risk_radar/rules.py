from __future__ import annotations

import re

from .models import PullRequestContext, RuleResult


def evaluate_rules(context: PullRequestContext) -> list[RuleResult]:
    rules = [
        _prompt_or_system_instruction_change(context),
        _model_or_provider_change(context),
        _eval_coverage_drop(context),
        _safety_test_coverage_drop(context),
        _pii_or_sensitive_data_path_change(context),
        _auth_or_authorization_path_change(context),
        _secret_or_config_exposure_risk(context),
        _high_impact_change_without_tests(context),
    ]
    return rules


def _path_hits(files: list[str], keywords: tuple[str, ...]) -> list[str]:
    matches: list[str] = []
    for path in files:
        lowered = path.lower()
        if any(k in lowered for k in keywords):
            matches.append(path)
    return sorted(set(matches))


def _patch_hits(patches: list[str], pattern: re.Pattern[str]) -> bool:
    return any(pattern.search(patch) for patch in patches)


def _prompt_or_system_instruction_change(context: PullRequestContext) -> RuleResult:
    evidence = _path_hits(context.changed_files, ("prompt", "system", "instruction", "guardrail"))
    pattern = re.compile(r"system\s*prompt|assistant[_\s-]*instruction", re.IGNORECASE)
    trigger = bool(evidence) or _patch_hits(context.patches, pattern)
    return RuleResult(
        name="prompt_or_system_instruction_change",
        triggered=trigger,
        confidence=0.9 if trigger else 0.0,
        evidence_paths=evidence,
        explanation="Prompt and system directive changes can silently alter model behavior.",
    )


def _model_or_provider_change(context: PullRequestContext) -> RuleResult:
    evidence = _path_hits(context.changed_files, ("model", "provider", "llm", "inference"))
    pattern = re.compile(r"gpt-[\w-]+|claude|gemini|model\s*=|provider\s*=", re.IGNORECASE)
    trigger = bool(evidence) or _patch_hits(context.patches, pattern)
    return RuleResult(
        name="model_or_provider_change",
        triggered=trigger,
        confidence=0.9 if trigger else 0.0,
        evidence_paths=evidence,
        explanation="Model or provider shifts can alter quality, safety, and latency.",
    )


def _eval_coverage_drop(context: PullRequestContext) -> RuleResult:
    eval_paths = _path_hits(context.changed_files, ("eval/", "evaluation", "metrics", "benchmark"))
    removed_eval_lines = sum(
        1
        for patch in context.patches
        for line in patch.splitlines()
        if line.startswith("-") and any(k in line.lower() for k in ("test", "eval", "assert", "metric"))
    )
    added_eval_lines = sum(
        1
        for patch in context.patches
        for line in patch.splitlines()
        if line.startswith("+") and any(k in line.lower() for k in ("test", "eval", "assert", "metric"))
    )
    trigger = bool(eval_paths) and removed_eval_lines > added_eval_lines
    return RuleResult(
        name="eval_coverage_drop",
        triggered=trigger,
        confidence=0.75 if trigger else 0.0,
        evidence_paths=eval_paths,
        explanation="Potential reduction in evaluation checks detected in diff.",
    )


def _safety_test_coverage_drop(context: PullRequestContext) -> RuleResult:
    safety_paths = _path_hits(context.changed_files, ("safety", "policy", "toxicity", "harm", "jailbreak"))
    removed_safety_tests = sum(
        1
        for patch in context.patches
        for line in patch.splitlines()
        if line.startswith("-") and any(k in line.lower() for k in ("safety", "toxicity", "jailbreak", "policy_test"))
    )
    added_safety_tests = sum(
        1
        for patch in context.patches
        for line in patch.splitlines()
        if line.startswith("+") and any(k in line.lower() for k in ("safety", "toxicity", "jailbreak", "policy_test"))
    )
    trigger = bool(safety_paths) and removed_safety_tests > added_safety_tests
    return RuleResult(
        name="safety_test_coverage_drop",
        triggered=trigger,
        confidence=0.75 if trigger else 0.0,
        evidence_paths=safety_paths,
        explanation="Potential reduction in safety-oriented tests detected.",
    )


def _pii_or_sensitive_data_path_change(context: PullRequestContext) -> RuleResult:
    evidence = _path_hits(context.changed_files, ("pii", "privacy", "gdpr", "customer", "profile", "data"))
    pattern = re.compile(r"ssn|social\s*security|dob|email|phone|address", re.IGNORECASE)
    trigger = bool(evidence) or _patch_hits(context.patches, pattern)
    return RuleResult(
        name="pii_or_sensitive_data_path_change",
        triggered=trigger,
        confidence=0.8 if trigger else 0.0,
        evidence_paths=evidence,
        explanation="Data-path changes may affect privacy and compliance controls.",
    )


def _auth_or_authorization_path_change(context: PullRequestContext) -> RuleResult:
    evidence = _path_hits(context.changed_files, ("auth", "oauth", "token", "permission", "rbac", "acl"))
    pattern = re.compile(r"authorize|permission|rbac|acl|oauth|jwt", re.IGNORECASE)
    trigger = bool(evidence) or _patch_hits(context.patches, pattern)
    return RuleResult(
        name="auth_or_authorization_path_change",
        triggered=trigger,
        confidence=0.85 if trigger else 0.0,
        evidence_paths=evidence,
        explanation="Access-control changes carry elevated exploit risk.",
    )


def _secret_or_config_exposure_risk(context: PullRequestContext) -> RuleResult:
    evidence = _path_hits(context.changed_files, ("secret", ".env", "credentials", "config"))
    pattern = re.compile(
        r"(api[_-]?key|secret|token|password)\s*[:=]\s*[\"'][^\"']+[\"']",
        re.IGNORECASE,
    )
    trigger = bool(evidence) or _patch_hits(context.patches, pattern)
    return RuleResult(
        name="secret_or_config_exposure_risk",
        triggered=trigger,
        confidence=0.95 if trigger else 0.0,
        evidence_paths=evidence,
        explanation="Potential hard-coded secret or insecure config handling detected.",
    )


def _high_impact_change_without_tests(context: PullRequestContext) -> RuleResult:
    high_impact_paths = _path_hits(
        context.changed_files,
        (
            "agents/",
            "pipeline/",
            "api/",
            "auth",
            "security",
            "billing",
            "payment",
            "privacy",
        ),
    )
    test_paths = _path_hits(context.changed_files, ("tests/", "test_"))
    trigger = bool(high_impact_paths) and not bool(test_paths)
    return RuleResult(
        name="high_impact_change_without_tests",
        triggered=trigger,
        confidence=0.9 if trigger else 0.0,
        evidence_paths=high_impact_paths,
        explanation="Core/high-impact code changed without corresponding test updates.",
    )
