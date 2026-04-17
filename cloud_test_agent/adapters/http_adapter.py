from __future__ import annotations

from typing import Any

import httpx

from cloud_test_agent.models import HttpTemplate


class HttpAdapter:
    def execute(self, template: HttpTemplate, dry_run: bool = True) -> dict[str, Any]:
        if dry_run:
            return {
                "dry_run": True,
                "name": template.name,
                "method": template.method,
                "url": template.url,
                "status_code": 200,
                "response_json": {"ok": True, "echo": {"headers": template.headers, "json": template.json_body}},
            }

        with httpx.Client(timeout=template.timeout_seconds, verify=True) as client:
            resp = client.request(
                template.method.upper(),
                template.url,
                headers=template.headers,
                json=template.json_body,
                data=template.data_body,
            )
            payload: dict[str, Any] = {
                "dry_run": False,
                "name": template.name,
                "method": template.method,
                "url": template.url,
                "status_code": resp.status_code,
                "headers": dict(resp.headers),
                "text": resp.text[:5000],
            }
            try:
                payload["response_json"] = resp.json()
            except Exception:
                pass
            return payload
