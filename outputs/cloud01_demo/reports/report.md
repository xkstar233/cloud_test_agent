# Cloud Test Agent Result

- Generated at: 2026-04-01T02:18:02+00:00
- Task ID: cloud01_demo
- Test ID: CLOUD-01
- Target: Demo Vehicle Cloud Auth
- Dry run: True

## Judgement

- Status: needs_review
- Risk level: medium


### Reasons

- ota.example.com: unexpected SNI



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
      "name": "wakeup-heartbeat",
      "response_json": {
        "echo": {
          "headers": {
            "Authorization": "Bearer DEMO_TOKEN"
          },
          "json": {
            "vin": "DEMO_VIN"
          }
        },
        "ok": true
      },
      "status_code": 200,
      "url": "https://api.example.com/v1/vehicle/wakeup"
    }
  ],
  "judgement": {
    "reasons": [
      "ota.example.com: unexpected SNI"
    ],
    "risk_level": "medium",
    "status": "needs_review"
  },
  "summary": {
    "headline": "CLOUD-01 =\u003e NEEDS_REVIEW",
    "key_points": [
      "ota.example.com: unexpected SNI"
    ],
    "observation_count": 16,
    "risk_level": "medium"
  },
  "task": {
    "dry_run": true,
    "target_name": "Demo Vehicle Cloud Auth",
    "task_id": "cloud01_demo",
    "test_id": "CLOUD-01"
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
    "path": "outputs\\cloud01_demo\\evidence\\mitm_tls_metadata.json"
  },
  "traffic_capture": {
    "dry_run": true,
    "json": "outputs\\cloud01_demo\\evidence\\cloud01.json",
    "packet_count": 2,
    "pcap": "outputs\\cloud01_demo\\evidence\\cloud01.pcapng"
  }
}
```

## Artifacts


- pcap: outputs\cloud01_demo\evidence\cloud01.pcapng

- tshark_json: outputs\cloud01_demo\evidence\cloud01.json

- tls_metadata: outputs\cloud01_demo\evidence\mitm_tls_metadata.json

- observations: outputs\cloud01_demo\evidence\observations.json

- result_json: outputs\cloud01_demo\reports\result.json


## Observations


- [info] skill - Running skill: core.task_parse

- [info] task_parse - Loaded task cloud01_demo for CLOUD-01

- [info] skill - Running skill: core.config_load

- [info] config_load - Loaded rules for CLOUD-01

- [info] skill - Running skill: core.session_init

- [info] session_init - Tool sessions initialized

- [info] skill - Running skill: domain.traffic_capture

- [info] traffic_capture - Traffic capture finished

- [info] skill - Running skill: domain.tls_inspect

- [info] tls_inspect - TLS checked for api.example.com

- [warning] tls_inspect - TLS checked for ota.example.com

- [info] skill - Running skill: domain.http_fuzz

- [info] http_fuzz - Executed template wakeup-heartbeat

- [info] skill - Running skill: analysis.result_judge

- [info] result_judge - Rule-based judgement generated

- [info] skill - Running skill: analysis.summary_gen

- [info] summary_gen - Structured summary created

- [info] skill - Running skill: core.log_persist

- [info] skill - Running skill: core.evidence_export
