"""Deterministic userPromptSubmitted hook to detect and block credentials in prompts."""

import json
import re
import sys

SECRET_PATTERNS = [
    (
        re.compile(r"(?i)\b(password|passwd|pwd|secret|token|api[_-]?key)\b\s*(?:is|[:=])\s*([^\s,;\"']+)"),
        r"\1=[REDACTED]",
    ),
    (
        re.compile(r"(?i)\b(user\s*name|username|login)\b\s*(?:is|[:=])\s*([^\s,;\"']+)"),
        r"\1=[MASKED_USER]",
    ),
    (
        re.compile(r"\b(ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,})\b"),
        "[REDACTED_TOKEN]",
    ),
]


def collect_strings(obj) -> str:
    if isinstance(obj, str):
        return obj
    if isinstance(obj, dict):
        return " ".join(collect_strings(v) for v in obj.values())
    if isinstance(obj, list):
        return " ".join(collect_strings(item) for item in obj)
    return ""


def mask_secrets(text: str) -> tuple[str, bool]:
    masked = text
    found = False
    for pattern, replacement in SECRET_PATTERNS:
        updated, count = pattern.subn(replacement, masked)
        if count > 0:
            found = True
            masked = updated
    return masked, found


def main() -> int:
    raw = sys.stdin.read().strip()
    payload = json.loads(raw) if raw else {}

    prompt_text = collect_strings(payload)
    masked_preview, has_secret = mask_secrets(prompt_text)

    if has_secret:
        reason = (
            "Blocked by hook_prompt_guard.py: credential detected in prompt. "
            f"Remove sensitive values before sending ({masked_preview})."
        )
        response = {
            "continue": False,
            "stopReason": reason,
            "decision": "block",
            "reason": reason,
        }
        print(json.dumps(response))
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())