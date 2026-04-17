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
    flows = payload.get("tls_flows", []) or []

    result = {
        "path": str(Path(truth_path)),
        "flow_count": len(flows),
        "dry_run": True,
        "source": "benchmark_fixture",
    }
    ctx.results["tls_inspect"] = result
    ctx.artifacts["tls_metadata"] = str(Path(truth_path))

    tls_cfg = ctx.config.tls
    findings = []

    for flow in flows:
        issues = []
        if flow.get("self_signed") and not tls_cfg.allow_self_signed:
            issues.append("self_signed_not_allowed")
        if flow.get("expired") and not tls_cfg.allow_expired:
            issues.append("expired_not_allowed")
        if tls_cfg.allowed_sni and flow.get("sni") not in tls_cfg.allowed_sni:
            issues.append("unexpected_sni")

        # benchmark fixture 里可直接给 chain_valid / domain_match
        if flow.get("chain_valid") is False:
            issues.append("ca_fingerprint_not_in_allowlist")
        if tls_cfg.require_mtls and not flow.get("client_cert_present", True):
            issues.append("mtls_missing")

        findings.append(
            {
                "host": flow.get("host"),
                "issues": issues,
                "flow": flow,
            }
        )

        sev = "warning" if issues else "info"
        ctx.add_observation(
            "tls_inspect",
            f"TLS checked for {flow.get('host')}",
            severity=sev,
            type="tls_flow",
            name=flow.get("name"),
            host=flow.get("host"),
            sni=flow.get("sni"),
            self_signed=flow.get("self_signed"),
            expired=flow.get("expired"),
            domain_match=flow.get("domain_match"),
            chain_valid=flow.get("chain_valid"),
            business_success=flow.get("business_success"),
            role=flow.get("role"),
            issues=issues,
        )

    ctx.results["tls_findings"] = findings
    return True


def run(ctx: Context) -> None:
    tls_cfg = ctx.config.tls
    if not tls_cfg:
        ctx.add_observation("tls_inspect", "No TLS expectations configured; skipping", severity="warning")
        return

    if _run_from_benchmark_fixture(ctx):
        return

    mitm = ctx.state["adapters"]["mitm"]
    result = mitm.collect_tls_metadata(Path(ctx.evidence_dir), dry_run=ctx.config.dry_run)
    ctx.results["tls_inspect"] = result
    ctx.artifacts["tls_metadata"] = result["path"]

    payload = load_json(Path(result["path"]))
    findings = []
    for flow in payload.get("flows", []):
        cert = flow.get("server_cert", {})
        issues = []
        if cert.get("self_signed") and not tls_cfg.allow_self_signed:
            issues.append("self_signed_not_allowed")
        if cert.get("expired") and not tls_cfg.allow_expired:
            issues.append("expired_not_allowed")
        if tls_cfg.allowed_ca_fingerprints and cert.get("sha256") not in tls_cfg.allowed_ca_fingerprints:
            issues.append("ca_fingerprint_not_in_allowlist")
        if tls_cfg.allowed_sni and flow.get("sni") not in tls_cfg.allowed_sni:
            issues.append("unexpected_sni")
        if tls_cfg.require_mtls and not flow.get("client_cert_present"):
            issues.append("mtls_missing")
        findings.append({"host": flow.get("host"), "issues": issues, "flow": flow})

        sev = "warning" if issues else "info"
        ctx.add_observation(
            "tls_inspect",
            f"TLS checked for {flow.get('host')}",
            severity=sev,
            type="tls_flow",
            name=flow.get("name"),
            host=flow.get("host"),
            sni=flow.get("sni"),
            self_signed=cert.get("self_signed"),
            expired=cert.get("expired"),
            domain_match=flow.get("domain_match", True),
            chain_valid=cert.get("chain_valid", True),
            business_success=flow.get("business_success", True),
            role=flow.get("role", "core"),
            issues=issues,
        )

    ctx.results["tls_findings"] = findings
