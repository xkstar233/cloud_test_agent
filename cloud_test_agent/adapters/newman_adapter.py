from __future__ import annotations

from pathlib import Path
from typing import Any

from cloud_test_agent.utils import run_command


class NewmanAdapter:
    def __init__(self, newman_bin: str = "newman") -> None:
        self.newman_bin = newman_bin

    def check(self) -> dict[str, Any]:
        code, out, err = run_command([self.newman_bin, "--version"])
        return {"ok": code == 0, "stdout": out[:200], "stderr": err[:200]}

    def run_collection(self, collection_path: str | Path, dry_run: bool = True) -> dict[str, Any]:
        if dry_run:
            return {"dry_run": True, "collection": str(collection_path), "status": "skipped"}
        code, out, err = run_command([self.newman_bin, "run", str(collection_path), "--reporters", "json"])
        return {"dry_run": False, "returncode": code, "stdout": out[:5000], "stderr": err[:5000]}
