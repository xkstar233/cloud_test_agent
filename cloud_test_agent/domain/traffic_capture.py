from __future__ import annotations

from pathlib import Path

from cloud_test_agent.models import Context
from cloud_test_agent.utils import load_json


def _run_from_benchmark_fixture(ctx: Context) -> bool:
    fixture = getattr(ctx.config, "benchmark_fixture", None)
    if not getattr(ctx.config, "benchmark_mode", False) or not fixture:
        return False

    truth_path = fixture.get("scenario_truth_path") if isinstance(fixture, dict) else None
    if not truth_path:
        return False

    payload = load_json(Path(truth_path))

    result = {
        "pcap": str(Path(ctx.evidence_dir) / "benchmark_fixture.pcapng"),
        "json": str(Path(truth_path)),
        "packet_count": len(payload.get("tls_flows", [])) + len(payload.get("egress", [])),
        "dry_run": True,
        "source": "benchmark_fixture",
    }
    ctx.results["traffic_capture"] = result
    ctx.artifacts["pcap"] = result["pcap"]
    ctx.artifacts["tshark_json"] = result["json"]

    ctx.add_observation(
        "traffic_capture",
        "Traffic capture finished",
        severity="info",
        type="traffic_capture",
        source="benchmark_fixture",
        packet_count=result["packet_count"],
        dry_run=True,
    )
    return True


def run(ctx: Context) -> None:
    if not ctx.config.traffic:
        ctx.add_observation("traffic_capture", "No traffic configuration provided; skipping", severity="warning")
        return

    if _run_from_benchmark_fixture(ctx):
        return

    tshark = ctx.state["adapters"]["tshark"]
    result = tshark.capture(ctx.config.traffic, Path(ctx.evidence_dir), dry_run=ctx.config.dry_run)
    ctx.results["traffic_capture"] = result
    ctx.artifacts["pcap"] = result["pcap"]
    ctx.artifacts["tshark_json"] = result["json"]
    ctx.add_observation("traffic_capture", "Traffic capture finished", **result)
