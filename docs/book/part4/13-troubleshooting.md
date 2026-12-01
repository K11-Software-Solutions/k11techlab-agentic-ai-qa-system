# 13. How to Troubleshoot Runs and Recover Quickly

This chapter provides a practical diagnostic path for common failures.

## Symptom: webhook accepted but no meaningful run output

Checks:

- API logs for background task errors
- checkpoint database write permissions
- malformed PR payload fields

## Symptom: many agent errors in one run

Checks:

- MCP endpoint reachability
- token and credential validity
- per-service latency and timeout logs

High simultaneous agent failure usually indicates integration outage rather than product issues.

## Symptom: run stuck at human review

Checks:

- risk threshold and consensus flags
- approval endpoint payload shape
- Slack command wiring and permissions

Confirm run_id matches the paused checkpoint thread.

## Symptom: verdict quality degrades over time

Checks:

- model version changes
- prompt drift in planning or reporting agents
- dataset and evaluation baseline changes

Use controlled replay from eval data to isolate behavior changes.

## Symptom: duplicate issue tickets

Checks:

- defect de-duplication query logic
- ticket label strategy
- race conditions in multi-run concurrency

## Recovery playbook

1. Stabilize integrations first.
2. Re-run a known baseline PR.
3. Compare outputs with prior known-good run.
4. Adjust thresholds only after infrastructure is healthy.

Next: [Chapter 14](14-extending.md)
