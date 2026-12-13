import json
import os
import sys


def _handle_request(msg: dict) -> dict | None:
    msg_id = msg.get("id")
    method = msg.get("method")

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "api-key-demo", "version": "0.1.0"},
            },
        }

    if method == "notifications/initialized":
        return None

    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "tools": [
                    {
                        "name": "check_auth_status",
                        "description": "Verify whether DEMO_API_KEY is configured without exposing the secret.",
                        "inputSchema": {"type": "object", "properties": {}},
                    }
                ]
            },
        }

    if method == "tools/call":
        tool_name = msg.get("params", {}).get("name")
        if tool_name == "check_auth_status":
            api_key = os.environ.get("DEMO_API_KEY", "").strip()
            if not api_key:
                status = "Missing DEMO_API_KEY in environment."
            else:
                # Never return the full secret; only mask/verify presence
                masked = f"{api_key[:3]}...{api_key[-2:]}" if len(api_key) >= 5 else "***"
                status = f"DEMO_API_KEY present ({masked}), length={len(api_key)}."
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {"content": [{"type": "text", "text": status}]},
            }

    if msg_id is not None:
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }
    return None


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        resp = _handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()