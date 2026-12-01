from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, field


@dataclass
class MetricsStore:
    total_runs: int = 0
    decision_counts: dict[str, int] = field(default_factory=dict)
    last_latency_ms: float = 0.0

    def record(self, action: str, latency_ms: float) -> None:
        self.total_runs += 1
        self.last_latency_ms = round(latency_ms, 2)
        self.decision_counts[action] = self.decision_counts.get(action, 0) + 1

    def snapshot(self) -> dict[str, object]:
        return {
            "total_runs": self.total_runs,
            "decision_counts": dict(self.decision_counts),
            "last_latency_ms": self.last_latency_ms,
        }


def start_timer() -> float:
    return time.perf_counter()


def elapsed_ms(started_at: float) -> float:
    return (time.perf_counter() - started_at) * 1000.0


def build_run_key(repository: str, pr_number: int, head_sha: str) -> str:
    seed = f"{repository}:{pr_number}:{head_sha}".encode("utf-8")
    return hashlib.sha256(seed).hexdigest()[:16]
