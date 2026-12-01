# 5. How Phase 2 Dispatches Specialist Agents in Parallel

Phase 2 is where the workload runs. Suites from Phase 1 are dispatched to specialist agents in parallel.

## Why parallel dispatch

PR feedback quality depends on breadth and latency. Running agents concurrently gives both:

- broader defect classes in one run
- shorter total runtime than serial execution

The graph uses reducers to merge concurrent writes safely.

## Specialist agents and coverage

- API agent: endpoint and contract behavior.
- Playwright agent: key user journeys.
- Performance agent: threshold checks and load behavior.
- Security agent: secret leaks and high-risk patterns.
- Data agent: migration and integrity checks.
- Cross-browser agent: browser compatibility.
- Accessibility agent: WCAG-focused audits.
- Regression agent: replay of historical cases.

## Agent output contract

Each agent returns a structured result including:

- pass and fail counts
- defects list with severity
- metadata and timing
- optional error field

A consistent contract enables deterministic aggregation in Phase 3.

## Timeouts and retries

Agents implement bounded execution and retry behavior for transient failures. This protects overall throughput and prevents one unstable integration from stalling the full run.

## Defect quality model

Defects should be:

- specific enough to reproduce
- tagged with suite and severity
- connected to PR context where possible

A defect without context is expensive triage debt.

## Handling partial failures

Production pipelines should expect partial outages. In this system, partial failures are preserved as structured errors and contribute to cautious final recommendations.

## Performance tuning guidance

- Keep suite payloads compact.
- Prefer deterministic scenarios for smoke coverage.
- Use targeted retries, not unlimited retries.
- Track per-agent p95 duration and failure rates.

These controls keep signal quality high while preserving CI budgets.

Next: [Chapter 6](06-phase3.md)
