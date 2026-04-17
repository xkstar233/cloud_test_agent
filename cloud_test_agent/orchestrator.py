from __future__ import annotations

from pathlib import Path

from cloud_test_agent import analysis
from cloud_test_agent.analysis import result_judge, summary_gen
from cloud_test_agent.config_loader import load_task_config
from cloud_test_agent.core import config_load, evidence_export, log_persist, session_init, task_parse
from cloud_test_agent.domain import http_fuzz, ip_geo_check, ota_verify, pkg_tamper, replay_attack, tls_inspect, traffic_capture
from cloud_test_agent.models import Context
from cloud_test_agent.pipelines import PIPELINES
from cloud_test_agent.registry import SkillRegistry
from cloud_test_agent.utils import ensure_dir


def build_registry() -> SkillRegistry:
    reg = SkillRegistry()
    reg.register("core.task_parse", task_parse.run)
    reg.register("core.config_load", config_load.run)
    reg.register("core.session_init", session_init.run)
    reg.register("core.log_persist", log_persist.run)
    reg.register("core.evidence_export", evidence_export.run)

    reg.register("domain.traffic_capture", traffic_capture.run)
    reg.register("domain.tls_inspect", tls_inspect.run)
    reg.register("domain.http_fuzz", http_fuzz.run)
    reg.register("domain.replay_attack", replay_attack.run)
    reg.register("domain.ota_verify", ota_verify.run)
    reg.register("domain.pkg_tamper", pkg_tamper.run)
    reg.register("domain.ip_geo_check", ip_geo_check.run)

    reg.register("analysis.result_judge", result_judge.run)
    reg.register("analysis.summary_gen", summary_gen.run)
    return reg


def create_context(config_path: str) -> Context:
    cfg = load_task_config(config_path)
    run_dir = ensure_dir(Path(cfg.output_dir) / cfg.task_id)
    evidence_dir = ensure_dir(run_dir / "evidence")
    report_dir = ensure_dir(run_dir / "reports")
    return Context(
        config=cfg,
        run_dir=run_dir,
        evidence_dir=evidence_dir,
        report_dir=report_dir,
    )


def run_task(config_path: str) -> Context:
    ctx = create_context(config_path)
    reg = build_registry()
    chain = PIPELINES.get(ctx.config.test_id)
    if not chain:
        raise ValueError(f"Unsupported test id: {ctx.config.test_id}")
    reg.run_chain(chain, ctx)
    return ctx
