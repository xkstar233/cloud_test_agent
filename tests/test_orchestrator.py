from cloud_test_agent.orchestrator import run_task


def test_run_cloud01_demo():
    ctx = run_task("configs/cloud01_demo.yaml")
    assert ctx.config.test_id == "CLOUD-01"
    assert "report_md" in ctx.artifacts
    assert ctx.judgement is not None
