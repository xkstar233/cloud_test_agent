from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from cloud_test_agent.models import Context


def run(ctx: Context) -> None:
    test_id = ctx.config.test_id
    rule_path = Path("rules") / f"{test_id.lower()}.yaml"
    if not rule_path.exists():
        ctx.add_observation("config_load", f"No dedicated rule file found for {test_id}; judgement may be limited", severity="warning")
        ctx.state["rules"] = {}
        return
    payload: dict[str, Any] = yaml.safe_load(rule_path.read_text(encoding="utf-8"))
    ctx.state["rules"] = payload
    ctx.add_observation("config_load", f"Loaded rules for {test_id}", rule_path=str(rule_path))
