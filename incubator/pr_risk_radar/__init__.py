"""PR Risk Radar service package."""

from .scoring import evaluate_pull_request

__all__ = ["evaluate_pull_request"]
