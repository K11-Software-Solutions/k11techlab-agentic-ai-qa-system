# 10. How to Read Verdicts, Defects, Errors, and Audit Trails

Automation only helps when output is legible and actionable.

## Primary artifacts

A complete run usually yields:

- pipeline state snapshot
- aggregated summary and verdict
- per-agent result records
- defect payloads
- optional Jira tickets
- optional Slack notifications

## Verdict semantics

The Phase 3 summary reports `PASS`, `FAIL`, or `NEEDS_REVIEW` and records a `verdict_reason`.

| Verdict | What to review |
| --- | --- |
| `PASS` | Confirm tests ran and covered the change. The aggregator can also emit a low-risk fallback `PASS` when no test cases ran. |
| `FAIL` | Check for critical defects, a test pass rate below 95%, or a high-risk run that lost test evidence because agents failed. |
| `NEEDS_REVIEW` | Read the reason, defect severity, and errors. This can indicate high-severity defects or limited evidence. |

Review `eval_passed` separately. It represents the report evaluation outcome, while the summary verdict describes Phase 3. When a reviewer rejects a paused run, the pipeline ends with a rejection report before the normal Phase 3 summary. Use the [reviewer walkthrough](../review-a-pr.md#read-the-result) to check the evidence in context.

## Defect interpretation model

Review defects in this order:

1. Critical security or data integrity findings
2. High-severity functional regressions
3. Performance threshold violations
4. Accessibility and cross-browser issues

This ordering reduces triage latency for merge-critical risks.

## Error interpretation

Errors are not noise. They are quality signal about environment reliability. Distinguish:

- product defects found by agents
- infrastructure or dependency failures preventing checks

Both impact confidence, but they require different remediation paths.

## Report consumption by role

- Developers: focus on reproducibility and fix scope.
- QA leads: focus on defect severity distribution and evidence completeness.
- Release managers: focus on verdict, risk trajectory, and unresolved blockers.

## Auditable trail

A robust run captures:

- who approved high-risk changes
- when decision occurred
- what evidence existed at decision time

This record enables post-incident analysis and governance reviews.

Next: [Chapter 11](../part4/11-evaluation.md)
