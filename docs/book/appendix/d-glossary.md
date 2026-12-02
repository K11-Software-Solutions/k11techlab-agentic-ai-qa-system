# Appendix D. How to Interpret Core Concepts and Pipeline Terminology

## Agent

A scoped component that performs one QA responsibility and returns structured output.

## CIPipelineState

The shared state object passed across graph nodes and phases.

## HITL

Human in the loop. A controlled pause for explicit human approval or rejection.

## MCP

Model Context Protocol service used as an external capability provider.

## Reducer

State merge function that safely combines concurrent writes from parallel nodes.

## Risk score

Numeric estimate, usually 0.0 to 1.0, used for routing and escalation decisions.

## Suite

A planned testing unit describing what to validate and with what priority.

## Verdict

The Phase 3 summary's `PASS`, `FAIL`, or `NEEDS_REVIEW` result. Review its reason and evidence alongside the separate report evaluation outcome.

## Checkpointer

Persistence mechanism that stores graph progress and enables resume behavior.

## Evaluation gate

Post-execution quality check combining run outcomes and model-based scoring metrics.
