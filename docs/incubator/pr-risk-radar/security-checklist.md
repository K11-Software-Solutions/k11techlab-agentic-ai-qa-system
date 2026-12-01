# PR Risk Radar Security Checklist

## Secrets handling

- Never log raw token, api_key, password, or secret values.
- Keep `GITHUB_TOKEN` in environment only.
- Use webhook HMAC verification with `GITHUB_WEBHOOK_SECRET` in non-local environments.

## Least privilege for GitHub token

Recommended minimum permissions:

- Pull requests: Read
- Issues: Read and Write (for PR comment upsert)
- Checks: Read and Write (for check-run publish)
- Metadata: Read

## Operational safety

- Set `PR_RISK_RADAR_PUBLISH_TO_GITHUB=false` in local testing.
- Keep `fail_open=false` in scoring policy for conservative behavior.
- Upload artifacts from CI and retain for audit trail.
