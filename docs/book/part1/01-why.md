# 1. How Specialist Agents Protect Pull Requests from Hidden Risk

A pull request can pass unit tests and still be dangerous. Most regressions that matter in production are not syntax errors; they are interactions across boundaries:

- API behavior shifts that break clients.
- Data migration assumptions that break old records.
- Performance regressions that only appear under load.
- Security mistakes hidden inside otherwise valid refactors.

Traditional CI pipelines catch fragments of this. The K11tech Agentic AI QA System combines those fragments into one risk-aware decision loop.

## The practical problem

Teams often have separate tools for linting, tests, security scans, and performance checks. The problem is not tool availability. The problem is orchestration:

- Which checks should run for this exact PR?
- In what order?
- How do we combine conflicting evidence?
- When should a human override automation?

This system answers those questions by turning QA into a stateful graph workflow.

## The design principle

The system follows three principles:

1. Context first
2. Parallel evidence gathering
3. Conservative verdicts

Context first means the pipeline reads the PR diff and surrounding knowledge before deciding what to test. Parallel evidence gathering means specialist agents execute independently and report structured outcomes. Conservative verdicts means uncertainty does not silently pass.

## Why multi-agent instead of one large prompt

A single general agent is easy to prototype but hard to trust in production. By splitting responsibilities, each agent can be scoped, tested, and monitored:

- API and browser checks focus on behavior.
- Security and data checks focus on risk vectors.
- Performance checks focus on operational fitness.
- Reporting agents turn evidence into action items.

This decomposition improves traceability and lowers blast radius when one capability degrades.

## Where human review matters

Automation should be strong, not absolute. High-risk changes need explicit accountability. The human-in-the-loop gate is triggered by risk threshold and consensus signals, then resumes with a recorded decision. This makes the final recommendation explainable to auditors and release governance.

## Outcome

The result is a CI quality gate that behaves like an engineering teammate:

- Reads context
- Chooses relevant checks
- Executes them in parallel
- Summarizes evidence
- Escalates when needed

Next: [Chapter 2](02-system.md)
