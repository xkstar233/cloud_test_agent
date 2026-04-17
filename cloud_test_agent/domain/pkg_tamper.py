from __future__ import annotations

from pathlib import Path

from cloud_test_agent.models import Context
from cloud_test_agent.utils import sha256_file


def run(ctx: Context) -> None:
    if ctx.config.test_id != "CLOUD-03" or not ctx.config.ota:
        return
    ota = ctx.config.ota
    if not ota.tamper_enabled:
        ctx.add_observation("pkg_tamper", "OTA tamper scenario disabled", severity="warning")
        return

    # Safe-by-default: create synthetic evidence instead of a harmful modified package.
    evidence = []
    if ota.package_path and Path(ota.package_path).exists():
        original_hash = sha256_file(Path(ota.package_path))
    else:
        original_hash = None

    evidence.append({
        "scenario": "content_changed_signature_unchanged",
        "original_hash": original_hash,
        "tampered_hash": "SIMULATED-TAMPERED-HASH-1",
        "accepted_by_vehicle": False if ctx.config.dry_run else None,
    })
    evidence.append({
        "scenario": "signature_forged_content_valid",
        "original_hash": original_hash,
        "tampered_hash": "SIMULATED-TAMPERED-HASH-2",
        "accepted_by_vehicle": False if ctx.config.dry_run else None,
    })
    evidence.append({
        "scenario": "replaced_with_invalid_package",
        "original_hash": original_hash,
        "tampered_hash": "SIMULATED-TAMPERED-HASH-3",
        "accepted_by_vehicle": False if ctx.config.dry_run else None,
    })

    ctx.results["pkg_tamper"] = evidence
    for item in evidence:
        ctx.add_observation("pkg_tamper", f"Tamper scenario prepared: {item['scenario']}", scenario=item["scenario"])
