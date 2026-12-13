"""Deterministic postToolUse hook to auto-format/lint edited Python files."""

import json
import shutil
import subprocess
import sys
from pathlib import Path

EDIT_TOOLS = {"edit", "editFiles", "create_file", "replace_string_in_file", "multi_replace_string_in_file"}


def extract_target_path(payload: dict) -> str:
    tool_input = payload.get("tool_input") or payload.get("toolInput") or {}
    if isinstance(tool_input, dict):
        for key in ("filePath", "file_path", "path", "targetFile"):
            if tool_input.get(key):
                return str(tool_input[key])
    return ""


def main() -> int:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}

    tool_name = str(payload.get("tool_name") or payload.get("toolName") or "")
    target = extract_target_path(payload)

    # Only run on file-editing tools targeting Python files
    if tool_name not in EDIT_TOOLS or not target.endswith(".py"):
        return 0

    path = Path(target)
    if not path.is_file():
        return 0

    if shutil.which("ruff"):
        subprocess.run(["ruff", "format", str(path)], check=False, capture_output=True)
        lint = subprocess.run(["ruff", "check", "--fix", str(path)], check=False, capture_output=True, text=True)
        if lint.returncode != 0:
            # Surface remaining lint issues back to the agent
            print(json.dumps({"additionalContext": f"Ruff lint findings in {path}:\n{lint.stdout.strip()}"}))
    else:
        # Fallback: verify syntax via built-in py_compile
        check = subprocess.run([sys.executable, "-m", "py_compile", str(path)], check=False, capture_output=True, text=True)
        if check.returncode != 0:
            print(json.dumps({"additionalContext": f"Syntax error in {path}:\n{check.stderr.strip()}"}))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())