# Cloud Platform & Connected Application Test Agent

A Python project for the **云平台与联网应用测试** module covering:

- `CLOUD-01` 云平台身份认证测试
- `CLOUD-02` 远程指令完整性与重放测试
- `CLOUD-03` OTA 服务器身份与包验证
- `CLOUD-04` 防数据直接出境测试

## Design choices

This implementation follows the uploaded technical plan in these ways:

- Python is the orchestration layer.
- `tshark` is the runtime traffic-capture core.
- `mitmproxy` is used for TLS/HTTP interception integration.
- `requests/httpx` and optional `Newman` integration are used for request execution.
- The project is organized as `core/`, `domain/`, and `analysis/` skills.
- Outputs are evidence packs and structured results instead of a final compliance report.

## Safety boundary

This repository is meant for **authorized defensive testing in controlled lab environments only**.

For high-risk actions such as:
- live replay against real vehicles,
- OTA package tampering,
- proxy-based TLS interception against production services,

the default implementation runs in **dry-run/mock mode** unless explicitly enabled in task configuration. The code provides extension points and adapters, but does not ship with weaponized payloads.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt

python -m cloud_test_agent.main run --config configs/cloud01_demo.yaml
python -m cloud_test_agent.main run --config configs/cloud02_demo.yaml
python -m cloud_test_agent.main run --config configs/cloud03_demo.yaml
python -m cloud_test_agent.main run --config configs/cloud04_demo.yaml
```

## Project structure

```text
cloud_test_agent/
  adapters/
  analysis/
  core/
  domain/
  templates/
  main.py
configs/
rules/
evidence/
reports/
tests/
```

## Notes

- `configs/*.yaml` are runnable demo tasks.
- `rules/*.yaml` contain rule-driven judgement logic.
- `evidence/` and `reports/` are created at runtime.
- `tests/` contains unit tests for rule judgement and orchestrator flow.
