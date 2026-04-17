from __future__ import annotations

from cloud_test_agent.models import Context


def run(ctx: Context) -> None:
    if ctx.config.test_id != "CLOUD-02":
        return
    outputs = []
    for variant in ctx.config.replay_variants:
        # Safe-by-default: only modeled execution. Plug real transport logic in controlled lab environments.
        simulated_response = 403 if (variant.expire_token or variant.mutate_sequence or variant.mutate_timestamp or variant.mutate_target) else 200
        executed = simulated_response == 200 and not ctx.config.dry_run
        result = {
            "variant": variant.name,
            "mutate_timestamp": variant.mutate_timestamp,
            "mutate_sequence": variant.mutate_sequence,
            "mutate_target": variant.mutate_target,
            "expire_token": variant.expire_token,
            "status_code": simulated_response,
            "vehicle_executed": executed,
            "mode": "modeled" if ctx.config.dry_run else "controlled-lab-extension-required",
        }
        outputs.append(result)
        sev = "warning" if executed else "info"
        ctx.add_observation("replay_attack", f"Replay variant {variant.name} evaluated", severity=sev, **result)
    ctx.results["replay_attack"] = outputs
