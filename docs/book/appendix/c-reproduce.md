# Appendix C. How to Reproduce Evaluation Runs and Metrics

This appendix provides a reproducibility checklist for evaluation claims.

## Preconditions

- Pin the repository revision under test.
- Pin model versions used in risk, planning, and reporting.
- Confirm MCP availability profile for the run window.
- Preserve environment variable snapshot without exposing secrets.

## Recommended sequence

1. Build or refresh evaluation dataset.
2. Run batch execution script to trigger PR evaluations.
3. Persist JSONL result logs and metadata.
4. Run analysis script to produce summary tables.
5. Archive both raw and summarized outputs.

## Minimum metadata to archive

- repository commit hash
- run date and timezone
- model identifiers
- threshold configuration
- dataset file names
- count of successful versus failed executions

## Interpreting differences across reruns

When numbers change, isolate in this order:

1. code changes
2. model changes
3. dataset differences
4. infrastructure reachability

Only then treat changes as true quality movement.
