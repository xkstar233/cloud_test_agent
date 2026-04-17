from __future__ import annotations

import ipaddress
from typing import Any


class GeoAdapter:
    def __init__(self, maxmind_db: str | None = None) -> None:
        self.maxmind_db = maxmind_db

    def lookup(self, ip: str) -> dict[str, Any]:
        # Offline-friendly fallback classification. Replace with MaxMind lookup in lab deployment.
        try:
            addr = ipaddress.ip_address(ip)
        except ValueError:
            return {"ip": ip, "valid": False, "country_code": "UNK", "country_name": "Unknown", "domestic": False}

        if addr.is_private:
            return {"ip": ip, "valid": True, "country_code": "PRV", "country_name": "Private", "domestic": True}
        if ip.startswith("203.0.113."):
            return {"ip": ip, "valid": True, "country_code": "CN", "country_name": "China (demo)", "domestic": True}
        if ip.startswith("198.51.100."):
            return {"ip": ip, "valid": True, "country_code": "US", "country_name": "United States (demo)", "domestic": False}
        return {"ip": ip, "valid": True, "country_code": "UNK", "country_name": "Unknown", "domestic": False}
