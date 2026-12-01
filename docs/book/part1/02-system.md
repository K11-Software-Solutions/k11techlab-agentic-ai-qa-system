# 2. How the System Architecture, Components, and Execution Flow Fit Together

The system is implemented as a LangGraph pipeline with four major sections:

1. Phase 1 analysis and planning
2. HITL gate decision
3. Phase 2 specialist execution
4. Phase 3 reporting and evaluation

## End-to-end flow

1. A GitHub pull_request webhook reaches the API service.
2. The webhook server fetches PR diff text and starts a run.
3. Phase 1 agents collect context, retrieve knowledge, score risk, and generate a targeted plan.
4. If risk is high, the graph pauses at HITL and waits for approve or reject.
5. Phase 2 dispatches specialist agents in parallel using the planned suites.
6. Phase 3 aggregates results, drafts a QA report, files defects, and sends notifications.
7. Evaluation nodes compute quality signals and produce final gate metadata.

## Repository map

- agents/: specialist QA and orchestration-facing agents.
- pipeline/: graph composition, state model, phase subgraphs, HITL, evaluation.
- api/: webhook and control plane endpoints.
- mcps/: typed wrappers for external MCP servers.
- eval/: dataset and evaluation scripts.
- tests/: unit, integration, and e2e coverage.

## Agent topology

The system defines fourteen agents:

- Four in Phase 1: PR context, knowledge retrieval, risk scoring, test planning.
- Eight in Phase 2: API, browser, performance, security, data, accessibility, cross-browser, regression.
- Two in Phase 3: report generation and defect filing.

Each agent returns structured test and defect artifacts rather than free-form narrative.

## MCP dependency model

Seven MCP servers provide external capabilities:

- GitHub
- Playwright
- k6
- Jira
- Postgres
- Slack
- Knowledge Store

If MCP services are unreachable, the system degrades predictably: errors are captured in state and reflected in final verdict context.

## State and checkpointing

Every run is identified by run_id and persisted through a checkpointer. This allows:

- Reliable pause and resume at HITL boundaries.
- Recovery after process restart.
- Deterministic status lookup through API endpoints.

## Why this architecture scales

The pipeline scales because expensive checks run concurrently and because state reducers merge outputs safely. New suites can be introduced with minimal graph changes by adding new agent mappings in Phase 2.

Next: [Chapter 3](03-setup.md)
