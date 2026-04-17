from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from cloud_test_agent.models import (
    GeoConfig,
    HttpTemplate,
    OtaConfig,
    ReplayVariant,
    TaskConfig,
    TlsExpectations,
    ToolPaths,
    TrafficCaptureConfig,
)


def _instantiate_task(data: dict[str, Any]) -> TaskConfig:
    tool_paths = ToolPaths(**data.get("tool_paths", {}))
    traffic = TrafficCaptureConfig(**data["traffic"]) if data.get("traffic") else None
    tls = TlsExpectations(**data["tls"]) if data.get("tls") else None
    http_templates = [HttpTemplate(**item) for item in data.get("http_templates", [])]
    replay_variants = [ReplayVariant(**item) for item in data.get("replay_variants", [])]
    ota = OtaConfig(**data["ota"]) if data.get("ota") else None
    geo = GeoConfig(**data["geo"]) if data.get("geo") else None
    return TaskConfig(
        task_id=data["task_id"],
        test_id=data["test_id"],
        target_name=data["target_name"],
        output_dir=data["output_dir"],
        dry_run=data.get("dry_run", True),
        manual_confirm_required=data.get("manual_confirm_required", True),
        tool_paths=tool_paths,
        traffic=traffic,
        tls=tls,
        http_templates=http_templates,
        replay_variants=replay_variants,
        ota=ota,
        geo=geo,
        feature_triggers=data.get("feature_triggers", []),
        metadata=data.get("metadata", {}),
    )


def load_task_config(path: str | Path) -> TaskConfig:
    content = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return _instantiate_task(content)


def load_rules(path: str | Path) -> dict[str, Any]:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))
