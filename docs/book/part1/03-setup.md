# 3. How to Install, Configure, and Run the System for the First Time

This chapter provides a practical setup path for local execution.

## Prerequisites

- Python 3.11 or newer
- Docker and Docker Compose
- Git
- OpenAI API key
- GitHub token
- Optional tokens for Jira and Slack integrations

## Local installation

1. Create a virtual environment.
2. Install repository requirements.
3. Configure runtime environment variables.

Typical sequence:

- python -m venv .venv
- .venv\\Scripts\\activate on Windows
- pip install -r requirements.txt

## Environment configuration

Copy the environment template and provide credentials and service URLs.

Required variables usually include:

- OPENAI_API_KEY
- GITHUB_TOKEN
- TARGET_BASE_URL
- GITHUB_MCP_URL
- PLAYWRIGHT_MCP_URL
- K6_MCP_URL
- JIRA_MCP_URL
- POSTGRES_MCP_URL
- SLACK_MCP_URL
- KNOWLEDGE_STORE_MCP_URL

## Start dependencies

If your compose stack includes the MCP services:

- docker compose up -d
- docker compose ps

Then run webhook API:

- uvicorn api.webhook:app --host 0.0.0.0 --port 9000 --reload

## Validate setup health

1. Confirm API health endpoint returns ok.
2. Confirm each MCP URL is reachable.
3. Run unit tests before first webhook test.

Common quick checks:

- pytest tests/unit -v
- pytest tests/integration -v

## First dry run

Use the webhook endpoint with a sample pull_request payload or call run_pipeline programmatically. Verify that:

- run_id is generated
- status endpoint returns state
- report and verdict fields are populated

## Operational recommendation

Treat this stack as an internal quality control service:

- Isolate credentials per environment.
- Keep checkpoint storage persistent in shared environments.
- Monitor MCP health separately from pipeline health.

Next: [Chapter 4](../part2/04-phase1.md)
