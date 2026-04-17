from __future__ import annotations

from cloud_test_agent.models import Context


def run(ctx: Context) -> None:
    cfg = ctx.config
    ctx.results["task"] = {
        "task_id": cfg.task_id,
        "test_id": cfg.test_id,
        "target_name": cfg.target_name,
        "dry_run": cfg.dry_run,
    }
    ctx.add_observation("task_parse", f"Loaded task {cfg.task_id} for {cfg.test_id}", test_id=cfg.test_id)
