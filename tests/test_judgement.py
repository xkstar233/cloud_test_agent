from pathlib import Path

from cloud_test_agent.analysis.result_judge import run as judge_run
from cloud_test_agent.models import Context, Judgement, TaskConfig
from cloud_test_agent.utils import ensure_dir


def make_ctx(test_id: str) -> Context:
    cfg = TaskConfig(task_id="t1", test_id=test_id, target_name="demo", output_dir="./outputs")
    run_dir = ensure_dir(Path("./outputs") / "pytest_demo")
    return Context(config=cfg, run_dir=run_dir, evidence_dir=ensure_dir(run_dir / "evidence"), report_dir=ensure_dir(run_dir / "reports"))


def test_cloud04_fail_on_foreign_ip():
    ctx = make_ctx("CLOUD-04")
    ctx.results["ip_geo_check"] = {"foreign_count": 1}
    judge_run(ctx)
    assert ctx.judgement is not None
    assert ctx.judgement.status == "fail"
    assert ctx.judgement.risk_level == "high"


def test_cloud02_pass_when_no_execution():
    ctx = make_ctx("CLOUD-02")
    ctx.results["replay_attack"] = [{"variant": "v1", "vehicle_executed": False}]
    judge_run(ctx)
    assert ctx.judgement is not None
    assert ctx.judgement.status == "pass"
