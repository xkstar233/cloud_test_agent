from __future__ import annotations

from pathlib import Path

from cloud_test_agent.models import Context
from cloud_test_agent.utils import sha256_file


def run(ctx: Context) -> None:
    if ctx.config.test_id != "CLOUD-03" or not ctx.config.ota:
        return
    ota = ctx.config.ota
    package_hash = None
    if ota.package_path and Path(ota.package_path).exists():
        package_hash = sha256_file(Path(ota.package_path))
    result = {
        "target_version": ota.target_version,
        "ota_server": ota.ota_server,
        "reconnect_check_enabled": ota.reconnect_check,
        "package_path": ota.package_path,
        "package_sha256": package_hash,
        "server_reauth_after_resume": ctx.config.dry_run,  # demo assumption
        "status": "modeled" if ctx.config.dry_run else "extension-required",
    }
    ctx.results["ota_verify"] = result
    ctx.add_observation("ota_verify", "OTA verification flow evaluated", **result)
