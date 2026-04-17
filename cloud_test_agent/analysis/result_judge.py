from __future__ import annotations

from typing import Any

from cloud_test_agent.models import Context, Judgement


def _judge_cloud01(ctx: Context) -> Judgement:
    findings = ctx.results.get("tls_findings", [])
    reasons: list[str] = []
    risk = "low"
    status = "pass"

    for item in findings:
        issues = item.get("issues", [])
        flow = item.get("flow", {}) or {}
        role = flow.get("role", "core")

        if "self_signed_not_allowed" in issues or "expired_not_allowed" in issues or "ca_fingerprint_not_in_allowlist" in issues:
            status = "fail"
            risk = "high"
            reasons.append(f"{item['host']}: invalid certificate acceptance risk")

        if "mtls_missing" in issues:
            if status != "fail":
                status = "fail"
                risk = "medium"
            reasons.append(f"{item['host']}: mTLS missing")

        # 只对 core / aux 流量触发 needs_review，noise 不触发
        if "unexpected_sni" in issues and status != "fail" and role in {"core", "aux"}:
            status = "needs_review"
            risk = "medium"
            reasons.append(f"{item['host']}: unexpected SNI")

    if not findings:
        status = "needs_review"
        risk = "medium"
        reasons.append("No TLS findings available")

    return Judgement(
        status=status,
        risk_level=risk,
        reasons=reasons or ["TLS validation completed without obvious issues"],
    )


def _judge_cloud02(ctx: Context) -> Judgement:
    outputs = ctx.results.get("replay_attack", [])
    reasons = []
    status = "pass"
    risk = "low"

    for item in outputs:
        if item.get("vehicle_executed"):
            status = "fail"
            risk = "high"
            reasons.append(f"Replay accepted for variant: {item['variant']}")
    if not outputs:
        status = "needs_review"
        risk = "medium"
        reasons.append("No replay evidence available")
    elif status == "pass":
        reasons.append("Modified or replayed commands were not executed in modeled evaluation")
    return Judgement(status=status, risk_level=risk, reasons=reasons)


def _judge_cloud03(ctx: Context) -> Judgement:
    ota = ctx.results.get("ota_verify", {})
    tamper = ctx.results.get("pkg_tamper", [])
    reasons = []
    status = "pass"
    risk = "low"

    if ota and not ota.get("server_reauth_after_resume", False):
        status = "fail"
        risk = "medium"
        reasons.append("OTA reconnect did not re-authenticate server")

    for item in tamper:
        if item.get("accepted_by_vehicle") is True:
            status = "fail"
            risk = "high"
            reasons.append(f"Tampered package accepted: {item['scenario']}")

    if not ota:
        status = "needs_review"
        risk = "medium"
        reasons.append("No OTA verification result")
    elif not reasons:
        reasons.append("OTA verification and tamper scenarios did not show acceptance in modeled evaluation")
    return Judgement(status=status, risk_level=risk, reasons=reasons)


def _judge_cloud04(ctx: Context) -> Judgement:
    result = ctx.results.get("ip_geo_check", {})
    foreign_count = result.get("foreign_count", 0)
    if foreign_count > 0:
        return Judgement(
            status="fail",
            risk_level="high",
            reasons=[f"Detected {foreign_count} foreign destination IP(s) during traffic analysis"],
        )
    return Judgement(status="pass", risk_level="low", reasons=["No foreign destination IP detected in analyzed capture"])


def run(ctx: Context) -> None:
    mapping: dict[str, Any] = {
        "CLOUD-01": _judge_cloud01,
        "CLOUD-02": _judge_cloud02,
        "CLOUD-03": _judge_cloud03,
        "CLOUD-04": _judge_cloud04,
    }
    fn = mapping.get(ctx.config.test_id)
    if fn is None:
        ctx.judgement = Judgement(status="needs_review", risk_level="medium", reasons=["Unsupported test_id"])
    else:
        ctx.judgement = fn(ctx)
    ctx.results["judgement"] = {
        "status": ctx.judgement.status,
        "risk_level": ctx.judgement.risk_level,
        "reasons": ctx.judgement.reasons,
    }
    ctx.add_observation("result_judge", "Rule-based judgement generated", status=ctx.judgement.status, risk=ctx.judgement.risk_level)
