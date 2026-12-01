from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml

_DEFAULT_POLICY_PATH = Path("docs/incubator/pr-risk-radar/v1-scoring-policy.yaml")


def policy_path() -> Path:
    env_path = os.getenv("PR_RISK_RADAR_POLICY_PATH", "").strip()
    if env_path:
        return Path(env_path)
    return _DEFAULT_POLICY_PATH


def load_policy() -> dict[str, Any]:
    path = policy_path()
    if not path.exists():
        raise FileNotFoundError(f"PR Risk Radar policy file not found: {path}")

    content = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    _validate_policy(content)
    return content


def _validate_policy(policy: dict[str, Any]) -> None:
    required_keys = ("scoring", "bands", "rules", "adjustments", "policy")
    missing = [k for k in required_keys if k not in policy]
    if missing:
        raise ValueError(f"Policy missing required keys: {', '.join(missing)}")

    rules = policy.get("rules", {})
    if not rules:
        raise ValueError("Policy must include at least one rule")
