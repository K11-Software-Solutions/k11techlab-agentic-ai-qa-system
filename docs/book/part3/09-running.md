# 9. How to Trigger, Monitor, and Resume Pull Request Runs

This chapter describes practical run patterns from trigger to verdict.

## Webhook-driven run

1. GitHub sends pull_request event.
2. Webhook validates signature.
3. Run ID is generated.
4. Background task invokes pipeline.
5. Status endpoint tracks progress.

This mode is the default for CI/CD integration.

## Manual API simulation

For local validation, post a minimal payload to webhook endpoint or invoke run_pipeline directly from Python. Use this when testing graph logic without full GitHub integration.

## HITL continuation

When run pauses for human review:

- approve through API decision endpoint
- or use Slack slash command integration

The run continues from checkpoint rather than restarting.

## Monitoring a run

Use status endpoint with run_id to inspect:

- current verdict fields
- defect count
- evaluation pass status
- accumulated errors

Combine this with logs for timing and failure diagnosis.

## Typical run timeline

- Fast PRs with low risk: Phase 1 and Phase 2 complete quickly, no HITL stop.
- High-risk PRs: paused at HITL, resumed after approval, then proceeds.
- Infra-constrained runs: agent errors increase and verdict confidence drops.

## CI integration guidance

- Keep `FAIL`, `NEEDS_REVIEW`, and runs with incomplete evidence out of automatic merge. Confirm the test counts and evaluation result before acting on a `PASS`.
- Publish report artifacts in CI summary.
- Link run_id to commit SHA and PR number in build metadata.

Next: [Chapter 10](10-output.md)
