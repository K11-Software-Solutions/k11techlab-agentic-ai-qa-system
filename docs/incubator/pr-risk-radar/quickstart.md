# PR Risk Radar Quickstart

This quickstart replays saved PR payloads and emits audit artifacts in under 10 minutes.

## 1) Install dependencies

```bash
pip install -r requirements.txt
```

## 2) Replay a high-risk fixture

```bash
python -m incubator.pr_risk_radar.replay \
  --input docs/incubator/pr-risk-radar/fixtures/high-risk-payload.json \
  --output-dir artifacts/pr-risk-radar
```

Expected output includes `score`, `band`, `action`, and `artifact` path.

## 3) Replay a low-risk fixture

```bash
python -m incubator.pr_risk_radar.replay \
  --input docs/incubator/pr-risk-radar/fixtures/low-risk-payload.json \
  --output-dir artifacts/pr-risk-radar
```

## 4) Run PR Risk Radar tests

```bash
pytest tests/unit/test_pr_risk_radar.py tests/integration/test_pr_risk_radar_github_publish.py -q
```

## 5) Optional GitHub publishing

Set environment variables:

```env
PR_RISK_RADAR_PUBLISH_TO_GITHUB=true
GITHUB_TOKEN=<github token>
PR_RISK_RADAR_DETAILS_URL_BASE=https://your-dashboard.example.com
```

Then start the service:

```bash
uvicorn incubator.pr_risk_radar.app:app --host 0.0.0.0 --port 9100 --reload
```
