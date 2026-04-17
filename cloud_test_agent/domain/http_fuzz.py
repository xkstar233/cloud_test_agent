from __future__ import annotations

from cloud_test_agent.adapters.http_adapter import HttpAdapter
from cloud_test_agent.models import Context


def run(ctx: Context) -> None:
    if not ctx.config.http_templates:
        ctx.add_observation("http_fuzz", "No HTTP templates configured; skipping", severity="warning")
        return
    adapter = HttpAdapter()
    outputs = []
    for item in ctx.config.http_templates:
        result = adapter.execute(item, dry_run=ctx.config.dry_run)
        outputs.append(result)
        ctx.add_observation("http_fuzz", f"Executed template {item.name}", status_code=result.get("status_code"))
    ctx.results["http_fuzz"] = outputs
