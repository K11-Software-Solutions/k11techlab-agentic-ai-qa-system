# Appendix A. How to Use Commands for Setup, Testing, and Operations

## Setup

- python -m venv .venv
- .venv\\Scripts\\activate
- pip install -r requirements.txt

## Local run

- uvicorn api.webhook:app --host 0.0.0.0 --port 9000 --reload
- docker compose up -d
- docker compose ps

## Makefile targets

- make install
- make lint
- make check-syntax
- make test
- make test-unit
- make test-integration
- make test-e2e
- make run-webhook
- make docker-up
- make docker-down
- make docker-logs

## Evaluation scripts

- python eval/00_scaffold_repos.py
- python eval/01_collect_dataset.py
- python eval/02_label_dataset.py
- python eval/03_run_evaluation.py
- python eval/04_analyse_results.py

## HITL decision examples

Approve:

- POST /api/hitl/decision with run_id, decision=approve, reviewer

Reject:

- POST /api/hitl/decision with run_id, decision=reject, reviewer, comment
