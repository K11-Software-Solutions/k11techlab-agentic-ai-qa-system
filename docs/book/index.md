# Agentic AI QA System

## Evidence-First Pull Request Quality Gates with LangGraph and Specialist Agents

K11 Software Solutions
First edition, November 2026

This book documents the K11tech Agentic AI QA System as implemented in this repository. It explains how the system reasons about pull-request risk, dispatches specialist QA agents in parallel, pauses for human approval when risk is high, and produces an auditable release recommendation.

Unlike generic AI testing examples, this system is opinionated for CI/CD: fail closed on uncertainty, preserve full run state, and generate artifacts that are useful to developers, QA leads, and release managers.

## Who this book is for

- QA engineers and SDETs implementing automated PR quality gates.
- Platform and DevOps teams integrating AI-assisted checks into CI/CD.
- Architects and engineering leads designing risk-aware human-in-the-loop workflows.
- Researchers evaluating practical multi-agent orchestration patterns.

## How to read this book

- Learn the architecture quickly: Chapters 1 to 3.
- Understand internal mechanics: Chapters 4 to 7.
- Operate and tune the system: Chapters 8 to 10.
- Evaluate confidence and limits: Chapters 11 to 14.
- Use command and API details: Appendices A to D.

## Contents

### Part I - Why and What

1. [How Specialist Agents Protect Pull Requests from Hidden Risk](part1/01-why.md)
2. [How the System Architecture, Components, and Execution Flow Fit Together](part1/02-system.md)
3. [How to Install, Configure, and Run the System for the First Time](part1/03-setup.md)

### Part II - How It Works

4. [How Phase 1 Builds Context, Scores Risk, and Plans Tests](part2/04-phase1.md)
5. [How Phase 2 Dispatches Specialist Agents in Parallel](part2/05-phase2.md)
6. [How Phase 3 Aggregates Results and Drives Reporting Actions](part2/06-phase3.md)
7. [How Human-in-the-Loop Review Controls High-Risk Runs](part2/07-hitl.md)

### Part III - Operating the System

8. [How to Configure Models, Endpoints, and Runtime Profiles](part3/08-configuration.md)
9. [How to Trigger, Monitor, and Resume Pull Request Runs](part3/09-running.md)
10. [How to Read Verdicts, Defects, Errors, and Audit Trails](part3/10-output.md)

### Part IV - Trust, Limits, and Evolution

11. [How to Evaluate Quality with Datasets, Metrics, and Analysis](part4/11-evaluation.md)
12. [How to Work Within Known Limitations and Failure Modes](part4/12-limitations.md)
13. [How to Troubleshoot Runs and Recover Quickly](part4/13-troubleshooting.md)
14. [How to Extend the Platform with New Agents and Integrations](part4/14-extending.md)

### Appendices

- [A. How to Use Commands for Setup, Testing, and Operations](appendix/a-commands.md)
- [B. How to Use the HTTP API for Webhook, HITL, and Status](appendix/b-api.md)
- [C. How to Reproduce Evaluation Runs and Metrics](appendix/c-reproduce.md)
- [D. How to Interpret Core Concepts and Pipeline Terminology](appendix/d-glossary.md)

## System edition documented

- Repository: k11techlab-agentic-ai-qa-system
- Language: Python 3.11+
- Core framework: LangGraph
- Main execution mode: webhook-triggered PR analysis
- License for system code: Apache 2.0

Next: [Chapter 1](part1/01-why.md)
