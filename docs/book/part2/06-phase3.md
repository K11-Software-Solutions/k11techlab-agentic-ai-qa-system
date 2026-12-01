# 6. How Phase 3 Aggregates Results and Drives Reporting Actions

Phase 3 converts raw agent outputs into operational decisions and developer actions.

## Core responsibilities

- Aggregate multi-agent test evidence.
- Produce a readable QA summary.
- File actionable defects in issue tracking.
- Notify stakeholders through communication channels.

## Aggregation model

The aggregator should compute:

- total suites run
- total pass and fail counts
- defect counts by severity
- error counts by source
- final recommendation candidate

This summary becomes the backbone for release-gate decisions.

## Report generation

The reporting agent transforms structured state into a narrative that answers:

- What changed?
- What was tested?
- What failed and why?
- What must be fixed before merge?

A strong report is concise, evidence-based, and free from ambiguous language.

## Defect filing strategy

Defect filing should prioritize high and critical issues and avoid duplicate tickets. Ticket payloads should include:

- repository and PR linkage
- reproducible steps
- observed vs expected behavior
- severity rationale

If filing fails, the pipeline should still preserve unfixed defect evidence in state.

## Notification design

Notifications should carry enough context for immediate triage:

- run_id
- verdict
- risk level
- critical defect count
- links to report and tickets

Noise-heavy notifications reduce trust; concise summaries improve response speed.

## Final state handoff

By the end of Phase 3, state should contain everything needed for evaluation and audit:

- complete agent outputs
- aggregate summary
- defect references
- error ledger

Next: [Chapter 7](07-hitl.md)
