# Agentic AI QA System

## Evidence-First Pull Request Quality Gates with LangGraph and Specialist Agents

<div class="book-hero">
	<p><strong>K11 Software Solutions</strong></p>
	<p class="book-meta">First edition, November 2026</p>
	<p class="book-meta">Repository: k11techlab-agentic-ai-qa-system</p>
</div>

This book documents the K11tech Agentic AI QA System as implemented in this repository. It explains how the system reasons about pull-request risk, dispatches specialist QA agents in parallel, pauses for human approval when risk is high, and produces an auditable release recommendation.

The system records the risk assessment, test evidence, agent errors, and human decisions so developers, QA leads, and release managers can review the basis for each recommendation.

## Start here

- **Reviewing a pull request** — Follow [Review your first pull request](review-a-pr.md) to confirm the run, handle an approval request, and decide whether the evidence supports merging.
- **Setting up a test installation** — Start with [Install and configure the system](part1/03-setup.md), then check [the runtime settings](part3/08-configuration.md).
- **Diagnosing a stalled run** — Start with [Troubleshoot runs and recover](part4/13-troubleshooting.md).

## Author and research context

- Author: Kavita Jadhav
- Organization: K11 Software Solutions
- System focus: Autonomous pull-request quality assurance with risk-proportionate human review
- Related paper: Autonomous CI/CD Quality Assurance Using LangGraph Multi-Agent Orchestration and Risk-Proportionate Human-in-the-Loop Control, Zenodo, 2026

## How to cite this work

<div class="citation-block">
Jadhav, K. (2026). <em>Autonomous CI/CD Quality Assurance Using LangGraph Multi-Agent Orchestration and Risk-Proportionate Human-in-the-Loop Control</em>. Zenodo. https://doi.org/10.5281/zenodo.20543872
</div>

BibTeX:

```bibtex
@misc{jadhav2026agenticqa,
	author       = {Jadhav, Kavita},
	title        = {Autonomous CI/CD Quality Assurance Using LangGraph Multi-Agent Orchestration and Risk-Proportionate Human-in-the-Loop Control},
	year         = {2026},
	publisher    = {Zenodo},
	doi          = {10.5281/zenodo.20543872},
	url          = {https://doi.org/10.5281/zenodo.20543872}
}
```

## Who this book is for

- QA engineers and SDETs implementing automated PR quality gates.
- Platform and DevOps teams integrating AI-assisted checks into CI/CD.
- Architects and engineering leads designing risk-aware human-in-the-loop workflows.
- Researchers evaluating practical multi-agent orchestration patterns.

## How to read this book

- Learn the architecture quickly: Chapters 1 to 3.
- Understand internal mechanics: Chapters 4 to 7.
- Operate and tune the system: Chapters 8 to 10.
- Evaluate confidence and limits: Chapters 11 to 15.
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
15. [How the Book Evolved Across Editions and Updates](part4/15-book-changelog.md)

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
