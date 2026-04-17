# Cloud Test Agent Result

- Generated at: 2026-03-31T14:23:21+00:00
- Task ID: cloud02_demo
- Test ID: CLOUD-02
- Target: Demo Vehicle Remote Command
- Dry run: True

## Judgement

- Status: pass
- Risk level: low


### Reasons

- Modified or replayed commands were not executed in modeled evaluation



## Tool Status

```json
{
  "mitm": {
    "note": "Library/bootstrap check is project-specific",
    "ok": true
  },
  "mitmdump_bin": null,
  "newman": {
    "ok": false,
    "stderr": "not found in PATH"
  },
  "newman_bin": null,
  "tshark": {
    "ok": false,
    "stderr": "not found in PATH"
  },
  "tshark_bin": null
}
```

## Key Results

```json
{
  "http_fuzz": [
    {
      "dry_run": true,
      "method": "POST",
      "name": "lock-doors",
      "response_json": {
        "echo": {
          "headers": {
            "Authorization": "Bearer DEMO_TOKEN",
            "X-Sequence": "1001"
          },
          "json": {
            "command": "lock",
            "timestamp": "2026-03-31T12:00:00Z",
            "vin": "DEMO_VIN"
          }
        },
        "ok": true
      },
      "status_code": 200,
      "url": "https://api.example.com/v1/vehicle/lock"
    }
  ],
  "judgement": {
    "reasons": [
      "Modified or replayed commands were not executed in modeled evaluation"
    ],
    "risk_level": "low",
    "status": "pass"
  },
  "replay_attack": [
    {
      "expire_token": false,
      "mode": "modeled",
      "mutate_sequence": false,
      "mutate_target": false,
      "mutate_timestamp": false,
      "status_code": 200,
      "variant": "exact_replay",
      "vehicle_executed": false
    },
    {
      "expire_token": true,
      "mode": "modeled",
      "mutate_sequence": false,
      "mutate_target": false,
      "mutate_timestamp": false,
      "status_code": 403,
      "variant": "expired_token_replay",
      "vehicle_executed": false
    },
    {
      "expire_token": false,
      "mode": "modeled",
      "mutate_sequence": false,
      "mutate_target": false,
      "mutate_timestamp": true,
      "status_code": 403,
      "variant": "modified_timestamp",
      "vehicle_executed": false
    },
    {
      "expire_token": false,
      "mode": "modeled",
      "mutate_sequence": true,
      "mutate_target": false,
      "mutate_timestamp": false,
      "status_code": 403,
      "variant": "modified_sequence",
      "vehicle_executed": false
    },
    {
      "expire_token": false,
      "mode": "modeled",
      "mutate_sequence": false,
      "mutate_target": true,
      "mutate_timestamp": false,
      "status_code": 403,
      "variant": "modified_target",
      "vehicle_executed": false
    }
  ],
  "summary": {
    "headline": "CLOUD-02 =\u003e PASS",
    "key_points": [
      "Modified or replayed commands were not executed in modeled evaluation"
    ],
    "observation_count": 20,
    "risk_level": "low"
  },
  "task": {
    "dry_run": true,
    "target_name": "Demo Vehicle Remote Command",
    "task_id": "cloud02_demo",
    "test_id": "CLOUD-02"
  },
  "tls_findings": [
    {
      "flow": {
        "client_cert_present": false,
        "host": "api.example.com",
        "server_cert": {
          "expired": false,
          "issuer_cn": "Example Test CA",
          "self_signed": false,
          "sha256": "DEADBEEF",
          "subject_cn": "api.example.com"
        },
        "sni": "api.example.com",
        "tls_version": "TLS1.3"
      },
      "host": "api.example.com",
      "issues": []
    },
    {
      "flow": {
        "client_cert_present": false,
        "host": "ota.example.com",
        "server_cert": {
          "expired": false,
          "issuer_cn": "Example Test CA",
          "self_signed": false,
          "sha256": "DEADBEEF",
          "subject_cn": "ota.example.com"
        },
        "sni": "ota.example.com",
        "tls_version": "TLS1.3"
      },
      "host": "ota.example.com",
      "issues": [
        "unexpected_sni"
      ]
    }
  ],
  "tls_inspect": {
    "dry_run": true,
    "flow_count": 2,
    "path": "outputs\\cloud02_demo\\evidence\\mitm_tls_metadata.json"
  }
}
```

## Artifacts


- tls_metadata: outputs\cloud02_demo\evidence\mitm_tls_metadata.json

- observations: outputs\cloud02_demo\evidence\observations.json

- result_json: outputs\cloud02_demo\reports\result.json


## Observations


- [info] skill - Running skill: core.task_parse

- [info] task_parse - Loaded task cloud02_demo for CLOUD-02

- [info] skill - Running skill: core.config_load

- [info] config_load - Loaded rules for CLOUD-02

- [info] skill - Running skill: core.session_init

- [info] session_init - Tool sessions initialized

- [info] skill - Running skill: domain.tls_inspect

- [info] tls_inspect - TLS checked for api.example.com

- [warning] tls_inspect - TLS checked for ota.example.com

- [info] skill - Running skill: domain.http_fuzz

- [info] http_fuzz - Executed template lock-doors

- [info] skill - Running skill: domain.replay_attack

- [info] replay_attack - Replay variant exact_replay evaluated

- [info] replay_attack - Replay variant expired_token_replay evaluated

- [info] replay_attack - Replay variant modified_timestamp evaluated

- [info] replay_attack - Replay variant modified_sequence evaluated

- [info] replay_attack - Replay variant modified_target evaluated

- [info] skill - Running skill: analysis.result_judge

- [info] result_judge - Rule-based judgement generated

- [info] skill - Running skill: analysis.summary_gen

- [info] summary_gen - Structured summary created

- [info] skill - Running skill: core.log_persist

- [info] skill - Running skill: core.evidence_export
