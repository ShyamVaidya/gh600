import json
import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "ledger.db"


def _get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            amount_inr REAL NOT NULL,
            note TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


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
                "serverInfo": {"name": "sqlite-ledger", "version": "0.1.0"},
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
                        "name": "add_entry",
                        "description": "Insert a ledger entry into SQLite.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "category": {"type": "string"},
                                "amount_inr": {"type": "number"},
                                "note": {"type": "string"},
                            },
                            "required": ["category", "amount_inr", "note"],
                        },
                    },
                    {
                        "name": "list_entries",
                        "description": "List all ledger entries from SQLite.",
                        "inputSchema": {"type": "object", "properties": {}},
                    },
                ]
            },
        }

    if method == "tools/call":
        params = msg.get("params", {})
        tool_name = params.get("name")
        args = params.get("arguments", {})
        with _get_conn() as conn:
            if tool_name == "add_entry":
                conn.execute(
                    "INSERT INTO entries (category, amount_inr, note) VALUES (?, ?, ?)",
                    (args["category"], float(args["amount_inr"]), args["note"]),
                )
                conn.commit()
                text = "Entry added."
            elif tool_name == "list_entries":
                rows = conn.execute(
                    "SELECT id, category, amount_inr, note FROM entries ORDER BY id DESC"
                ).fetchall()
                text = json.dumps(
                    [
                        {"id": r[0], "category": r[1], "amount_inr": r[2], "note": r[3]}
                        for r in rows
                    ]
                )
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {tool_name}"},
                }

        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {"content": [{"type": "text", "text": text}]},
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
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        response = _handle_request(request)
        if response is not None:
            sys.stdout.write(json.dumps(response) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()