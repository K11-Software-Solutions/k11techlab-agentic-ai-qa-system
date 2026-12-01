import json

import httpx
import pytest

from incubator.pr_risk_radar.github_publish import GitHubPublisher
from incubator.pr_risk_radar.render import marker


@pytest.mark.asyncio
async def test_publish_creates_comment_and_check_run(monkeypatch):
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)

        if request.method == "GET" and request.url.path == "/repos/org/repo/issues/42/comments":
            return httpx.Response(200, json=[])

        if request.method == "POST" and request.url.path == "/repos/org/repo/issues/42/comments":
            body = json.loads(request.content.decode("utf-8"))
            assert marker() in body["body"]
            return httpx.Response(201, json={"id": 123, "html_url": "https://github.com/org/repo/pull/42#issuecomment-123"})

        if request.method == "POST" and request.url.path == "/repos/org/repo/check-runs":
            body = json.loads(request.content.decode("utf-8"))
            assert body["name"] == "PR Risk Radar"
            assert body["head_sha"] == "abc123"
            assert body["conclusion"] == "failure"
            assert body["details_url"] == "https://example.com/pr/42"
            return httpx.Response(201, json={"id": 555, "html_url": "https://github.com/org/repo/runs/555"})

        return httpx.Response(404, json={"error": "unexpected route"})

    transport = httpx.MockTransport(handler)
    original_async_client = httpx.AsyncClient

    def patched_async_client(*args, **kwargs):
        kwargs["transport"] = transport
        return original_async_client(*args, **kwargs)

    import incubator.pr_risk_radar.github_publish as module

    monkeypatch.setattr(module.httpx, "AsyncClient", patched_async_client)

    publisher = GitHubPublisher(token="ghs_test")
    result = await publisher.publish(
        repository="org/repo",
        pr_number=42,
        head_sha="abc123",
        comment_body=f"{marker()}\nResult",
        action="block",
        details_url="https://example.com/pr/42",
    )

    assert result.comment_url == "https://github.com/org/repo/pull/42#issuecomment-123"
    assert result.check_run_url == "https://github.com/org/repo/runs/555"
    assert [r.method for r in seen] == ["GET", "POST", "POST"]


@pytest.mark.asyncio
async def test_publish_updates_existing_comment(monkeypatch):
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)

        if request.method == "GET" and request.url.path == "/repos/org/repo/issues/7/comments":
            return httpx.Response(
                200,
                json=[
                    {
                        "id": 77,
                        "body": f"{marker()}\nOld body",
                        "html_url": "https://github.com/org/repo/pull/7#issuecomment-77",
                    }
                ],
            )

        if request.method == "PATCH" and request.url.path == "/repos/org/repo/issues/comments/77":
            body = json.loads(request.content.decode("utf-8"))
            assert "Updated" in body["body"]
            return httpx.Response(200, json={"id": 77, "html_url": "https://github.com/org/repo/pull/7#issuecomment-77"})

        if request.method == "POST" and request.url.path == "/repos/org/repo/check-runs":
            body = json.loads(request.content.decode("utf-8"))
            assert body["conclusion"] == "neutral"
            return httpx.Response(201, json={"id": 88, "html_url": "https://github.com/org/repo/runs/88"})

        return httpx.Response(404, json={"error": "unexpected route"})

    transport = httpx.MockTransport(handler)
    original_async_client = httpx.AsyncClient

    def patched_async_client(*args, **kwargs):
        kwargs["transport"] = transport
        return original_async_client(*args, **kwargs)

    import incubator.pr_risk_radar.github_publish as module

    monkeypatch.setattr(module.httpx, "AsyncClient", patched_async_client)

    publisher = GitHubPublisher(token="ghs_test")
    result = await publisher.publish(
        repository="org/repo",
        pr_number=7,
        head_sha="def456",
        comment_body=f"{marker()}\nUpdated",
        action="warning",
    )

    assert result.comment_url == "https://github.com/org/repo/pull/7#issuecomment-77"
    assert result.check_run_url == "https://github.com/org/repo/runs/88"
    assert [r.method for r in seen] == ["GET", "PATCH", "POST"]
