# Appendix B. How to Use the HTTP API for Webhook, HITL, and Status

## Webhook and control plane

- POST /webhook/github
  - Purpose: receive GitHub pull_request events and trigger background runs
- POST /api/hitl/decision
  - Purpose: approve or reject paused high-risk runs
- POST /api/slack/command
  - Purpose: process slash-command approvals and rejections
- GET /api/pipeline/{run_id}/status
  - Purpose: inspect run summary, verdict, and evaluation fields
- GET /health
  - Purpose: liveness check

## Typical payloads

### HITL decision request

Fields:

- run_id string
- decision approve or reject
- reviewer string
- comment optional string
- pr_number optional integer
- repo_name optional string

### Status response

Fields:

- run_id
- eval_passed boolean or null
- verdict string or null
- defect_count integer or null
- error_count integer or null

## Integration note

Webhook route validates GitHub HMAC signature when secret is configured. In production this should always be enabled.
