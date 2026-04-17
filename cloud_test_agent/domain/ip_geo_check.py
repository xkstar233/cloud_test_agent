from __future__ import annotations

from pathlib import Path

from cloud_test_agent.adapters.geo_adapter import GeoAdapter
from cloud_test_agent.models import Context
from cloud_test_agent.utils import load_json


def run(ctx: Context) -> None:
    if ctx.config.test_id != "CLOUD-04" or not ctx.config.geo:
        return
    path = ctx.artifacts.get("tshark_json")
    if not path:
        ctx.add_observation("ip_geo_check", "No tshark JSON artifact found", severity="warning")
        return

    adapter = GeoAdapter(ctx.config.geo.maxmind_db)
    payload = load_json(Path(path))
    packets = payload.get("packets", payload if isinstance(payload, list) else [])
    seen = {}
    for pkt in packets:
        dst = pkt.get("ip.dst")
        if not dst or dst in ctx.config.geo.whitelist_ips:
            continue
        if dst not in seen:
            geo = adapter.lookup(dst)
            seen[dst] = {
                "geo": geo,
                "first_seen_epoch": pkt.get("frame.time_epoch"),
                "dst_port": pkt.get("tcp.dstport") or pkt.get("udp.dstport"),
                "sni": pkt.get("tls.handshake.extensions_server_name"),
            }

    foreign = {ip: item for ip, item in seen.items() if not item["geo"].get("domestic", False)}
    result = {
        "all_destinations": seen,
        "foreign_destinations": foreign,
        "foreign_count": len(foreign),
    }
    ctx.results["ip_geo_check"] = result
    for ip, item in foreign.items():
        ctx.add_observation(
            "ip_geo_check",
            f"Foreign destination detected: {ip}",
            severity="warning",
            ip=ip,
            country=item["geo"].get("country_name"),
            sni=item.get("sni"),
        )
