from __future__ import annotations

from pydantic import BaseModel, Field


class RuleResult(BaseModel):
    name: str
    triggered: bool
    confidence: float = Field(ge=0.0, le=1.0)
    evidence_paths: list[str] = Field(default_factory=list)
    explanation: str


class ScoreTrace(BaseModel):
    weighted_sum: float
    adjustment_sum: float
    raw_score: float
    normalized_score: float


class Decision(BaseModel):
    band: str
    action: str
    require_human_approval: bool
    required_reviewers: list[str] = Field(default_factory=list)


class EvaluationResult(BaseModel):
    score: float = Field(ge=0.0, le=1.0)
    decision: Decision
    score_trace: ScoreTrace
    rules: list[RuleResult]


class PullRequestContext(BaseModel):
    title: str = ""
    body: str = ""
    changed_files: list[str] = Field(default_factory=list)
    patches: list[str] = Field(default_factory=list)
    changed_file_count: int = 0
    lines_changed: int = 0
