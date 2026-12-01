# E. How to Run the PR Risk Radar Demo and Review Evidence

This appendix introduces the incubator app PR Risk Radar, which scores pull request risk for AI systems and emits explainable audit artifacts.

## What This Demo Covers

- Replay of realistic pull request webhook payloads.
- Deterministic scoring and policy actions.
- Artifact generation for audit and review.

## Run in One Command

From the repository root:

```bash
make pr-risk-radar-demo
```

This command replays both fixtures and prints a short summary of generated artifacts.

## Fixture Sources

- High-risk fixture: [docs/incubator/pr-risk-radar/fixtures/high-risk-payload.json](https://github.com/K11-Software-Solutions/k11techlab-agentic-ai-qa-system/blob/main/docs/incubator/pr-risk-radar/fixtures/high-risk-payload.json)
- Low-risk fixture: [docs/incubator/pr-risk-radar/fixtures/low-risk-payload.json](https://github.com/K11-Software-Solutions/k11techlab-agentic-ai-qa-system/blob/main/docs/incubator/pr-risk-radar/fixtures/low-risk-payload.json)

## Operational Guides

- Quickstart: [docs/incubator/pr-risk-radar/quickstart.md](https://github.com/K11-Software-Solutions/k11techlab-agentic-ai-qa-system/blob/main/docs/incubator/pr-risk-radar/quickstart.md)
- Security checklist: [docs/incubator/pr-risk-radar/security-checklist.md](https://github.com/K11-Software-Solutions/k11techlab-agentic-ai-qa-system/blob/main/docs/incubator/pr-risk-radar/security-checklist.md)

## Expected Outcome

A successful run produces JSON artifacts under `artifacts/pr-risk-radar/` with:

- Context hash
- Triggered factors and confidence
- Score trace
- Policy decision
- Run metadata
