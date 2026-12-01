from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx

from .render import marker


@dataclass
class PublishResult:
    comment_url: str | None = None
    check_run_url: str | None = None


class GitHubPublisher:
    def __init__(self, token: str, api_base: str = "https://api.github.com", timeout: float = 20.0) -> None:
        if not token:
            raise ValueError("GitHub token is required for publishing")
        self._token = token
        self._api_base = api_base.rstrip("/")
        self._timeout = timeout

    async def publish(
        self,
        *,
        repository: str,
        pr_number: int,
        head_sha: str,
        comment_body: str,
        action: str,
        details_url: str | None = None,
    ) -> PublishResult:
        async with httpx.AsyncClient(timeout=self._timeout, base_url=self._api_base) as client:
            comment = await self._upsert_comment(client, repository, pr_number, comment_body)
            check_run = await self._create_check_run(
                client,
                repository,
                head_sha,
                summary=comment_body,
                action=action,
                details_url=details_url,
            )

        return PublishResult(
            comment_url=comment.get("html_url"),
            check_run_url=check_run.get("html_url"),
        )

    async def _upsert_comment(
        self,
        client: httpx.AsyncClient,
        repository: str,
        pr_number: int,
        comment_body: str,
    ) -> dict[str, Any]:
        headers = self._headers()
        list_resp = await client.get(
            f"/repos/{repository}/issues/{pr_number}/comments",
            headers=headers,
            params={"per_page": 100},
        )
        list_resp.raise_for_status()
        comments = list_resp.json()

        found = None
        signature = marker()
        for item in comments:
            body = str(item.get("body", ""))
            if signature in body:
                found = item
                break

        if found:
            edit_resp = await client.patch(
                f"/repos/{repository}/issues/comments/{found['id']}",
                headers=headers,
                json={"body": comment_body},
            )
            edit_resp.raise_for_status()
            return edit_resp.json()

        create_resp = await client.post(
            f"/repos/{repository}/issues/{pr_number}/comments",
            headers=headers,
            json={"body": comment_body},
        )
        create_resp.raise_for_status()
        return create_resp.json()

    async def _create_check_run(
        self,
        client: httpx.AsyncClient,
        repository: str,
        head_sha: str,
        summary: str,
        action: str,
        details_url: str | None,
    ) -> dict[str, Any]:
        headers = self._headers()
        payload: dict[str, Any] = {
            "name": "PR Risk Radar",
            "head_sha": head_sha,
            "status": "completed",
            "conclusion": _action_to_conclusion(action),
            "output": {
                "title": "PR Risk Radar",
                "summary": summary[:65000],
            },
        }
        if details_url:
            payload["details_url"] = details_url

        resp = await client.post(
            f"/repos/{repository}/check-runs",
            headers=headers,
            json=payload,
        )
        resp.raise_for_status()
        return resp.json()

    def _headers(self) -> dict[str, str]:
        return {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {self._token}",
            "X-GitHub-Api-Version": "2022-11-28",
        }


def _action_to_conclusion(action: str) -> str:
    mapping = {
        "pass": "success",
        "warning": "neutral",
        "review_required": "action_required",
        "block": "failure",
    }
    return mapping.get(action, "failure")
