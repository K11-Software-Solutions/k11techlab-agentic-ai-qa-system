# 11. How to Evaluate Quality with Datasets, Metrics, and Analysis

This repository includes an evaluation workflow under eval/ for dataset preparation, run execution, and result analysis.

## Evaluation assets

Key scripts:

- 00_scaffold_repos.py
- 01_collect_dataset.py
- 02_label_dataset.py
- 03_run_evaluation.py
- 04_analyse_results.py

Key data artifacts include dataset JSON files, result JSONL logs, and summary CSV outputs.

## Evaluation goals

A sound evaluation should answer:

- Does the pipeline classify risky changes reliably?
- How often do verdicts align with labeled outcomes?
- What is the runtime cost per PR?
- Which agent classes contribute most to decision quality?

## Quality dimensions

The system blends execution outcomes with model-based scoring. Evaluation dimensions commonly include:

- functional detection quality
- relevance and faithfulness of generated summaries
- context utilization quality
- end-to-end stability under realistic PR traffic

## Interpreting repository results

Because data artifacts are retained in eval/data, you can reproduce analysis and compare across revisions. Use consistent environment assumptions when benchmarking to avoid confusing infrastructure drift with model regression.

## What to report

For each evaluation wave, capture:

- dataset version
- code revision under test
- model versions
- MCP availability profile
- aggregate confusion and error metrics
- runtime distribution

Without this metadata, comparison across runs is weak.

Next: [Chapter 12](12-limitations.md)
