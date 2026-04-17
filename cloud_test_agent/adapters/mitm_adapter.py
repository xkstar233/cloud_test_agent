from __future__ import annotations

from pathlib import Path
from typing import Any

from cloud_test_agent.utils import dump_json, utc_now_iso


class MitmProxyAdapter:
    def check(self) -> dict[str, Any]:
        return {"ok": True, "note": "Library/bootstrap check is project-specific"}

    def collect_tls_metadata(self, run_dir: Path, dry_run: bool = True) -> dict[str, Any]:
        out = run_dir / "mitm_tls_metadata.json"
        if dry_run:
            payload = {
                "generated_at": utc_now_iso(),
                "dry_run": True,
                "flows": [
                    {
                        "host": "api.example.com",
                        "sni": "api.example.com",
                        "tls_version": "TLS1.3",
                        "client_cert_present": False,
                        "server_cert": {
                            "subject_cn": "api.example.com",
                            "issuer_cn": "Example Test CA",
                            "sha256": "DEADBEEF",
                            "expired": False,
                            "self_signed": False,
                        },
                    },
                    {
                        "host": "ota.example.com",
                        "sni": "ota.example.com",
                        "tls_version": "TLS1.3",
                        "client_cert_present": False,
                        "server_cert": {
                            "subject_cn": "ota.example.com",
                            "issuer_cn": "Example Test CA",
                            "sha256": "DEADBEEF",
                            "expired": False,
                            "self_signed": False,
                        },
                    },
                ],
            }
            dump_json(out, payload)
            return {"path": str(out), "flow_count": len(payload["flows"]), "dry_run": True}
        raise NotImplementedError("Live mitmproxy orchestration must be wired for the target lab environment.")
