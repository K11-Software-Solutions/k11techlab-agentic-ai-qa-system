# 8. How to Configure Models, Endpoints, and Runtime Profiles

Configuration determines whether the system is useful in production or only in demos.

## Configuration layers

1. Environment variables
2. MCP endpoint topology
3. Model selections
4. Risk and gate thresholds
5. Persistence backend

## Key environment variables

Core variables:

- OPENAI_API_KEY
- GITHUB_TOKEN
- GITHUB_WEBHOOK_SECRET
- TARGET_BASE_URL

MCP URLs:

- GITHUB_MCP_URL
- PLAYWRIGHT_MCP_URL
- K6_MCP_URL
- JIRA_MCP_URL
- POSTGRES_MCP_URL
- SLACK_MCP_URL
- KNOWLEDGE_STORE_MCP_URL

Behavior flags and models:

- RISK_MODEL
- PLANNER_MODEL
- REPORT_MODEL
- HITL_RISK_THRESHOLD
- CHECKPOINT_DB

## Recommended environment profiles

- Local development: SQLite checkpointing, test tokens, verbose logs.
- Shared QA: stable MCP services, persistent DB, stricter webhook verification.
- Production gate: hardened secrets, explicit alerting, immutable audit retention.

## Runtime modes

- Webhook mode: pull_request events trigger asynchronous runs.
- Programmatic mode: direct function calls for local and test workflows.
- Streaming mode: event streaming for live UI updates.

## Secrets and safety

- Never hard-code API keys.
- Use per-environment secret scopes.
- Rotate tokens regularly.
- Restrict issue-tracker and Slack permissions to least privilege.

## Configuration drift control

Track configuration as code where possible, and validate MCP endpoint availability during startup checks. Drift between environments is a primary cause of inconsistent verdict behavior.

Next: [Chapter 9](09-running.md)
