"""Deterministic preToolUse hook script for command guardrails and audit logging."""

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

BLOCKED_PATTERNS = (
    "rm -rf",
    "drop table",
    "git reset --hard",
)


def main() -> int:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}

    tool_name = str(payload.get("tool_name") or payload.get("toolName") or "")
    tool_input = payload.get("tool_input") or payload.get("toolInput") or {}
    command_text = ""

    if isinstance(tool_input, dict):
        command_text = str(tool_input.get("command") or "")
    elif isinstance(tool_input, str):
        command_text = tool_input

    combined = f"{tool_name} {command_text}".lower()
    if any(pattern in combined for pattern in BLOCKED_PATTERNS):
        decision = {
            "permissionDecision": "deny",
            "permissionDecisionReason": "Blocked by hook_guard.py: destructive command pattern detected.",
        }
        print(json.dumps(decision))
        return 0

    log_path = Path.home() / ".copilot-hook-audit.log"
    timestamp = datetime.now(timezone.utc).isoformat()
    with log_path.open("a", encoding="utf-8") as handle:
        handle.write(f"{timestamp} | tool={tool_name} | cmd={command_text}\n")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())