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

Common verdict categories:

- APPROVED: evidence supports merge readiness.
- BLOCKED: critical failures or unacceptable risk.
- NEEDS_REVIEW: uncertainty or mixed signals require human judgment.

Interpret verdict together with risk factors and error ledger.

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
