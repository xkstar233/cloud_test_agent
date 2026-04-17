from __future__ import annotations

import argparse
import json
from pathlib import Path

from cloud_test_agent.orchestrator import run_task


def main() -> None:
    parser = argparse.ArgumentParser(description="Cloud connected application test agent")
    sub = parser.add_subparsers(dest="command", required=True)

    run_parser = sub.add_parser("run", help="Run a task from YAML config")
    run_parser.add_argument("--config", required=True, help="Path to YAML config")

    args = parser.parse_args()
    if args.command == "run":
        ctx = run_task(args.config)
        payload = {
            "task_id": ctx.config.task_id,
            "test_id": ctx.config.test_id,
            "judgement": None if not ctx.judgement else {
                "status": ctx.judgement.status,
                "risk_level": ctx.judgement.risk_level,
                "reasons": ctx.judgement.reasons,
            },
            "report_md": ctx.artifacts.get("report_md"),
            "result_json": ctx.artifacts.get("result_json"),
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
