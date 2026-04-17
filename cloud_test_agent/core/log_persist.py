from __future__ import annotations

from pathlib import Path

from cloud_test_agent.models import Context
from cloud_test_agent.utils import dump_json


def run(ctx: Context) -> None:
    obs_path = Path(ctx.evidence_dir) / "observations.json"
    payload = [
        {"kind": o.kind, "severity": o.severity, "message": o.message, "data": o.data}
        for o in ctx.observations
    ]
    dump_json(obs_path, payload)
    ctx.artifacts["observations"] = str(obs_path)
