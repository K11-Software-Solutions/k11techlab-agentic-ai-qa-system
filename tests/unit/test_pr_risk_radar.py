import hashlib
import hmac

from starlette.testclient import TestClient

from incubator.pr_risk_radar.app import app
from incubator.pr_risk_radar.config import load_policy
from incubator.pr_risk_radar.models import PullRequestContext
from incubator.pr_risk_radar.scoring import evaluate_pull_request


def _sample_payload() -> dict:
    return {
        "action": "opened",
        "repository": {"full_name": "K11-Software-Solutions/sample"},
        "pull_request": {
            "number": 17,
            "title": "Auth and model updates",
            "body": "This updates auth token handling and model provider.",
            "changed_files": 3,
            "additions": 15,
            "deletions": 3,
        },
        "files": [
            {
                "filename": "pipeline/auth_guard.py",
                "patch": "+ token = \"abc\"\n+ provider = \"openai\"\n",
            },
            {
                "filename": "pipeline/model_router.py",
                "patch": "+ model = \"gpt-5\"\n",
            },
            {
                "filename": "agents/safety_rules.py",
                "patch": "- safety_check_enabled = True\n",
            },
        ],
    }


def test_scoring_returns_decision_and_trace():
    policy = load_policy()
    context = PullRequestContext(
        title="Auth update",
        body="Adds new token logic",
        changed_files=["pipeline/auth.py", "pipeline/model.py"],
        patches=["+ token = \"abc\"\n+ model = \"gpt-5\""],
        changed_file_count=2,
        lines_changed=10,
    )

    result = evaluate_pull_request(context, policy=policy)

    assert 0.0 <= result.score <= 1.0
    assert result.decision.action in {"pass", "warning", "review_required", "block"}
    assert result.score_trace.normalized_score == result.score
    assert any(r.name == "model_or_provider_change" and r.triggered for r in result.rules)


def test_webhook_ignores_non_pr_events():
    client = TestClient(app)

    resp = client.post("/webhook/github", headers={"x-github-event": "push"}, json={"action": "opened"})

    assert resp.status_code == 200
    assert resp.json()["status"] == "ignored"


def test_webhook_processes_pull_request_event():
    client = TestClient(app)

    resp = client.post(
        "/webhook/github",
        headers={"x-github-event": "pull_request"},
        json=_sample_payload(),
    )

    assert resp.status_code == 202
    data = resp.json()
    assert data["status"] == "processed"
    assert "score" in data
    assert len(data["rules"]) == 8


def test_signature_validation_when_secret_configured(monkeypatch):
    client = TestClient(app)
    payload = _sample_payload()

    monkeypatch.setenv("GITHUB_WEBHOOK_SECRET", "test-secret")

    bad_resp = client.post(
        "/webhook/github",
        headers={
            "x-github-event": "pull_request",
            "x-hub-signature-256": "sha256=deadbeef",
        },
        json=payload,
    )
    assert bad_resp.status_code == 401

    import json

    raw_body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    signature = "sha256=" + hmac.new(b"test-secret", raw_body, hashlib.sha256).hexdigest()
    good_resp = client.post(
        "/webhook/github",
        headers={
            "x-github-event": "pull_request",
            "x-hub-signature-256": signature,
            "content-type": "application/json",
        },
        content=raw_body,
    )
    assert good_resp.status_code == 202
