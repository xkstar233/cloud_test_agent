from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from cloud_test_agent.models import TrafficCaptureConfig
from cloud_test_agent.utils import dump_json, run_command, utc_now_iso


class TsharkAdapter:
    def __init__(self, tshark_bin: str = "tshark") -> None:
        self.tshark_bin = tshark_bin

    def check(self) -> dict[str, Any]:
        code, out, err = run_command([self.tshark_bin, "--version"])
        return {"ok": code == 0, "stdout": out[:500], "stderr": err[:500]}

    def capture(self, cfg: TrafficCaptureConfig, run_dir: Path, dry_run: bool = True) -> dict[str, Any]:
        pcap = run_dir / cfg.output_pcap
        json_out = run_dir / cfg.tshark_json
        if dry_run:
            sample = {
                "generated_at": utc_now_iso(),
                "mode": "dry_run",
                "interface": cfg.interface,
                "bpf": cfg.bpf,
                "packets": [
                    {
                        "frame.time_epoch": "1710000000.001",
                        "ip.dst": "203.0.113.10",
                        "ip.src": "192.168.10.2",
                        "tcp.dstport": "443",
                        "tls.handshake.extensions_server_name": "api.example.com",
                    },
                    {
                        "frame.time_epoch": "1710000010.123",
                        "ip.dst": "198.51.100.25",
                        "ip.src": "192.168.10.2",
                        "tcp.dstport": "443",
                        "tls.handshake.extensions_server_name": "ota.example.com",
                    },
                ],
            }
            pcap.write_bytes(b"DRY-RUN-PCAP")
            dump_json(json_out, sample)
            return {"pcap": str(pcap), "json": str(json_out), "packet_count": len(sample["packets"]), "dry_run": True}

        cmd = [
            self.tshark_bin,
            "-i", cfg.interface,
            "-a", f"duration:{cfg.duration_seconds}",
            "-w", str(pcap),
        ]
        if cfg.bpf:
            cmd += ["-f", cfg.bpf]
        code, out, err = run_command(cmd, timeout=cfg.duration_seconds + 20)
        meta = {"returncode": code, "stdout": out[-1000:], "stderr": err[-1000:]}

        # Second pass for structured extraction
        fields_cmd = [self.tshark_bin, "-r", str(pcap), "-T", "json"]
        code2, out2, err2 = run_command(fields_cmd, timeout=60)
        if code2 == 0:
            json_out.write_text(out2, encoding="utf-8")
        else:
            dump_json(json_out, {"parse_error": err2})
        meta.update({"pcap": str(pcap), "json": str(json_out)})
        return meta
