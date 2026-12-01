# 12. How to Work Within Known Limitations and Failure Modes

Every automation system has operating boundaries. Making them explicit increases trust.

## Integration dependency

The pipeline relies on external MCP services. If those services are slow, unavailable, or misconfigured, evidence quality declines.

## LLM variability

Risk scoring and report generation depend on model behavior, which can shift over time. Prompt and model drift should be monitored like any other dependency change.

## Coverage constraints

Phase 2 agent coverage is broad, but not exhaustive:

- Deep domain-specific business logic may need custom suites.
- Performance checks can under-represent production traffic shape.
- Security scanning is not a full replacement for dedicated AppSec programs.

## False positives and false negatives

No detection system is perfect. Conservative routing helps, but organizations should still measure:

- blocked PRs later judged safe
- approved PRs that later caused incidents

These feedback loops are essential for threshold tuning.

## Environment realism

Local and test environments often differ from production in data volume, infrastructure, and auth topology. Interpret green status with that context.

## Governance limitation

Human review quality depends on reviewer discipline. HITL is only effective when reviewers receive clear evidence and follow consistent decision criteria.

Next: [Chapter 13](13-troubleshooting.md)
