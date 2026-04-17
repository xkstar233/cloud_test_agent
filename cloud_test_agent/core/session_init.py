from __future__ import annotations

from cloud_test_agent.adapters.mitm_adapter import MitmProxyAdapter
from cloud_test_agent.adapters.newman_adapter import NewmanAdapter
from cloud_test_agent.adapters.tshark_adapter import TsharkAdapter
from cloud_test_agent.models import Context
from cloud_test_agent.utils import which_or_none


def run(ctx: Context) -> None:
    cfg = ctx.config
    tshark = TsharkAdapter(cfg.tool_paths.tshark or "tshark")
    newman = NewmanAdapter(cfg.tool_paths.newman or "newman")
    mitm = MitmProxyAdapter()

    ctx.state["adapters"] = {
        "tshark": tshark,
        "newman": newman,
        "mitm": mitm,
    }

    ctx.tool_status["tshark_bin"] = which_or_none(cfg.tool_paths.tshark or "tshark")
    ctx.tool_status["newman_bin"] = which_or_none(cfg.tool_paths.newman or "newman")
    ctx.tool_status["mitmdump_bin"] = which_or_none(cfg.tool_paths.mitmdump or "mitmdump")

    tshark_status = tshark.check() if ctx.tool_status["tshark_bin"] else {"ok": False, "stderr": "not found in PATH"}
    newman_status = newman.check() if ctx.tool_status["newman_bin"] else {"ok": False, "stderr": "not found in PATH"}
    mitm_status = mitm.check()

    ctx.tool_status["tshark"] = tshark_status
    ctx.tool_status["newman"] = newman_status
    ctx.tool_status["mitm"] = mitm_status

    if not ctx.config.dry_run and not tshark_status.get("ok"):
        raise RuntimeError("tshark is required in non-dry-run mode")

    ctx.add_observation("session_init", "Tool sessions initialized", tool_status=ctx.tool_status)
