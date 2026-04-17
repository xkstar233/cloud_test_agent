from __future__ import annotations

from cloud_test_agent.models import Context


def run(ctx: Context) -> None:
    if not ctx.judgement:
        return
    summary = {
        "headline": f"{ctx.config.test_id} => {ctx.judgement.status.upper()}",
        "risk_level": ctx.judgement.risk_level,
        "key_points": ctx.judgement.reasons,
        "observation_count": len(ctx.observations),
    }
    ctx.results["summary"] = summary
    ctx.add_observation("summary_gen", "Structured summary created", **summary)
