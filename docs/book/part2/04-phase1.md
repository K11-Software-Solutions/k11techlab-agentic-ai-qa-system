# 4. How Phase 1 Builds Context, Scores Risk, and Plans Tests

Phase 1 decides what kind of quality work this PR deserves. Its outputs drive everything downstream.

## Inputs

Primary inputs:

- PR metadata: number, repository, author, base branch.
- Unified diff text.
- Changed file inventory.
- Prior knowledge retrieved from knowledge store.

## Nodes in Phase 1

1. PR context fetcher
2. Knowledge retriever
3. Risk assessor
4. Test planner

The first two nodes gather evidence. The second two transform that evidence into decisions.

## Risk scoring behavior

Risk scoring produces:

- risk_score from 0.0 to 1.0
- risk_factors list

Typical risk factors include authentication surface changes, migration scripts, critical endpoint edits, and dependency updates in sensitive paths.

The risk score is not the final verdict. It is a routing control signal for HITL.

## Test planning behavior

The planner emits structured suites with fields such as:

- suite_type
- priority
- focus_areas
- estimated_duration

This gives Phase 2 a dispatch contract. Agents do not guess what to run; they receive an explicit suite intent.

## Why Phase 1 quality matters

If Phase 1 is weak, Phase 2 becomes noisy and expensive. A good planner:

- avoids irrelevant checks
- increases defect signal density
- reduces mean time to actionable verdict

## Failure handling

When context retrieval fails:

- errors are appended to state
- defaults can still route execution
- uncertainty should be reflected in final summary

This fail-visible behavior prevents false confidence.

## Observability points

Track these metrics per run:

- Phase 1 duration
- number of planned suites
- retrieval hit quality
- risk score distribution by repo area

Over time, these metrics reveal whether your planning logic is over-triggering or under-scoping.

Next: [Chapter 5](05-phase2.md)
