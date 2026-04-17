from __future__ import annotations

from dataclasses import asdict, is_dataclass
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader

from cloud_test_agent.models import Context
from cloud_test_agent.utils import dump_json, utc_now_iso


def _jsonify_obj(obj: Any) -> Any:
    if is_dataclass(obj):
        return asdict(obj)
    if isinstance(obj, Path):
        return str(obj)
    if isinstance(obj, dict):
        return {k: _jsonify_obj(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_jsonify_obj(v) for v in obj]
    if isinstance(obj, tuple):
        return [_jsonify_obj(v) for v in obj]
    return obj


def run(ctx: Context) -> None:
    summary_path = Path(ctx.report_dir) / "result.json"

    observations_payload = [_jsonify_obj(o) for o in ctx.observations]

    payload = {
        "generated_at": utc_now_iso(),
        "task": _jsonify_obj(ctx.results.get("task", {})),
        "judgement": None if ctx.judgement is None else {
            "status": ctx.judgement.status,
            "risk_level": ctx.judgement.risk_level,
            "reasons": ctx.judgement.reasons,
        },
        "observations": observations_payload,
        "results": _jsonify_obj(ctx.results),
        "artifacts": _jsonify_obj(ctx.artifacts),
        "tool_status": _jsonify_obj(ctx.tool_status),
    }

    dump_json(summary_path, payload)
    ctx.artifacts["result_json"] = str(summary_path)

    template_dir = Path(__file__).resolve().parents[1] / "templates"
    env = Environment(loader=FileSystemLoader(str(template_dir)))
    template = env.get_template("report.md.j2")
    report_md = template.render(
        generated_at=utc_now_iso(),
        config=ctx.config,
        judgement=ctx.judgement,
        observations=observations_payload,
        results=ctx.results,
        artifacts=ctx.artifacts,
        tool_status=ctx.tool_status,
    )
    report_path = Path(ctx.report_dir) / "report.md"
    report_path.write_text(report_md, encoding="utf-8")
    ctx.artifacts["report_md"] = str(report_path)
