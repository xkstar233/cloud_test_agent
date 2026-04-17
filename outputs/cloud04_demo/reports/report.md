# Cloud Test Agent Result

- Generated at: 2026-03-31T14:23:29+00:00
- Task ID: cloud04_demo
- Test ID: CLOUD-04
- Target: Demo Cross-Border Data Test
- Dry run: True

## Judgement

- Status: pass
- Risk level: low


### Reasons

- No foreign destination IP detected in analyzed capture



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
  "ip_geo_check": {
    "all_destinations": {
      "198.51.100.25": {
        "dst_port": "443",
        "first_seen_epoch": "1710000010.123",
        "geo": {
          "country_code": "PRV",
          "country_name": "Private",
          "domestic": true,
          "ip": "198.51.100.25",
          "valid": true
        },
        "sni": "ota.example.com"
      },
      "203.0.113.10": {
        "dst_port": "443",
        "first_seen_epoch": "1710000000.001",
        "geo": {
          "country_code": "PRV",
          "country_name": "Private",
          "domestic": true,
          "ip": "203.0.113.10",
          "valid": true
        },
        "sni": "api.example.com"
      }
    },
    "foreign_count": 0,
    "foreign_destinations": {}
  },
  "judgement": {
    "reasons": [
      "No foreign destination IP detected in analyzed capture"
    ],
    "risk_level": "low",
    "status": "pass"
  },
  "summary": {
    "headline": "CLOUD-04 =\u003e PASS",
    "key_points": [
      "No foreign destination IP detected in analyzed capture"
    ],
    "observation_count": 12,
    "risk_level": "low"
  },
  "task": {
    "dry_run": true,
    "target_name": "Demo Cross-Border Data Test",
    "task_id": "cloud04_demo",
    "test_id": "CLOUD-04"
  },
  "traffic_capture": {
    "dry_run": true,
    "json": "outputs\\cloud04_demo\\evidence\\cloud04.json",
    "packet_count": 2,
    "pcap": "outputs\\cloud04_demo\\evidence\\cloud04.pcapng"
  }
}
```

## Artifacts


- pcap: outputs\cloud04_demo\evidence\cloud04.pcapng

- tshark_json: outputs\cloud04_demo\evidence\cloud04.json

- observations: outputs\cloud04_demo\evidence\observations.json

- result_json: outputs\cloud04_demo\reports\result.json


## Observations


- [info] skill - Running skill: core.task_parse

- [info] task_parse - Loaded task cloud04_demo for CLOUD-04

- [info] skill - Running skill: core.config_load

- [info] config_load - Loaded rules for CLOUD-04

- [info] skill - Running skill: core.session_init

- [info] session_init - Tool sessions initialized

- [info] skill - Running skill: domain.traffic_capture

- [info] traffic_capture - Traffic capture finished

- [info] skill - Running skill: domain.ip_geo_check

- [info] skill - Running skill: analysis.result_judge

- [info] result_judge - Rule-based judgement generated

- [info] skill - Running skill: analysis.summary_gen

- [info] summary_gen - Structured summary created

- [info] skill - Running skill: core.log_persist

- [info] skill - Running skill: core.evidence_export
