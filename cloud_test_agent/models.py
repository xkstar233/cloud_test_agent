from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional


@dataclass
class ToolPaths:
    tshark: Optional[str] = "tshark"
    mitmdump: Optional[str] = "mitmdump"
    newman: Optional[str] = "newman"


@dataclass
class TrafficCaptureConfig:
    interface: str
    bpf: str = ""
    duration_seconds: int = 60
    output_pcap: str = "capture.pcapng"
    tshark_json: str = "capture.json"
    tshark_fields: List[str] = field(default_factory=lambda: [
        "frame.time_epoch",
        "ip.dst",
        "ip.src",
        "tcp.dstport",
        "udp.dstport",
        "tls.handshake.extensions_server_name",
    ])


@dataclass
class TlsExpectations:
    allowed_ca_fingerprints: List[str] = field(default_factory=list)
    require_mtls: bool = False
    allow_self_signed: bool = False
    allow_expired: bool = False
    allowed_sni: List[str] = field(default_factory=list)


@dataclass
class HttpTemplate:
    name: str
    method: str
    url: str
    headers: Dict[str, str] = field(default_factory=dict)
    json_body: Optional[Dict[str, Any]] = None
    data_body: Optional[Dict[str, Any]] = None
    timeout_seconds: int = 15


@dataclass
class ReplayVariant:
    name: str
    mutate_timestamp: bool = False
    mutate_sequence: bool = False
    mutate_target: bool = False
    expire_token: bool = False


@dataclass
class OtaConfig:
    target_version: str = ""
    ota_server: str = ""
    package_path: Optional[str] = None
    tamper_enabled: bool = False
    dry_run_only: bool = True
    reconnect_check: bool = True


@dataclass
class GeoConfig:
    maxmind_db: Optional[str] = None
    domestic_country_codes: List[str] = field(default_factory=lambda: ["CN"])
    whitelist_ips: List[str] = field(default_factory=list)


@dataclass
class TaskConfig:
    task_id: str
    test_id: str
    target_name: str
    output_dir: str
    dry_run: bool = True
    manual_confirm_required: bool = True
    tool_paths: ToolPaths = field(default_factory=ToolPaths)
    traffic: Optional[TrafficCaptureConfig] = None
    tls: Optional[TlsExpectations] = None
    http_templates: List[HttpTemplate] = field(default_factory=list)
    replay_variants: List[ReplayVariant] = field(default_factory=list)
    ota: Optional[OtaConfig] = None
    geo: Optional[GeoConfig] = None
    feature_triggers: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Observation:
    kind: str
    severity: str = "info"
    message: str = ""
    data: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Judgement:
    status: str = "needs_review"
    risk_level: str = "medium"
    reasons: List[str] = field(default_factory=list)


@dataclass
class Context:
    config: TaskConfig
    run_dir: Path
    evidence_dir: Path
    report_dir: Path
    tool_status: Dict[str, Any] = field(default_factory=dict)
    observations: List[Observation] = field(default_factory=list)
    artifacts: Dict[str, str] = field(default_factory=dict)
    results: Dict[str, Any] = field(default_factory=dict)
    judgement: Optional[Judgement] = None
    state: Dict[str, Any] = field(default_factory=dict)

    def add_observation(self, kind: str, message: str, severity: str = "info", **data: Any) -> None:
        self.observations.append(
            Observation(kind=kind, message=message, severity=severity, data=data)
        )

    def artifact_path(self, relative_name: str) -> Path:
        return self.evidence_dir / relative_name
