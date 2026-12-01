import json
from pathlib import Path

from incubator.pr_risk_radar.replay import replay_payload
from incubator.pr_risk_radar.security import redact_text, sanitize_log_dict


def test_redact_text_masks_sensitive_values():
    value = "token=abc123 api_key=sk-xyz password=hunter2 secret=mysecret"
    redacted = redact_text(value)
    assert "abc123" not in redacted
    assert "sk-xyz" not in redacted
    assert "hunter2" not in redacted
    assert "mysecret" not in redacted
    assert redacted.count("[REDACTED]") == 4


def test_sanitize_log_dict_redacts_string_values():
    payload = {
        "event": "publish_error",
        "error": "token=ghp_secret",
        "count": 1,
    }
    clean = sanitize_log_dict(payload)
    assert clean["event"] == "publish_error"
    assert clean["count"] == 1
    assert "ghp_secret" not in clean["error"]


def test_replay_payload_generates_artifact(tmp_path):
    fixture_path = Path("docs/incubator/pr-risk-radar/fixtures/high-risk-payload.json")
    payload = json.loads(fixture_path.read_text(encoding="utf-8"))

    result = replay_payload(payload, output_dir=str(tmp_path))

    assert result["repository"] == "K11-Software-Solutions/sample"
    assert result["pr_number"] == 101
    assert 0.0 <= result["score"] <= 1.0
    assert Path(result["artifact"]).exists()
