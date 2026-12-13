# Completed Work
- Added `src/currency_converter.py` with USD-to-INR/EUR conversion and input validation.
- Added `tests/test_currency_converter.py` with conversion and invalid-input coverage.
- Added MCP servers in `mcp_tools/` for SQLite ledger operations and API-key auth checks.
- Added SQLite ledger data in `data/ledger.db` and VS Code MCP configuration in `.vscode/mcp.json`.

# MCP & Auth State
- MCP servers: `sqlite-ledger` (stdio), `api-key-demo` (stdio), `microsoft-learn` (HTTP).
- Environment variable names: `DEMO_API_KEY`.

# Verification Status
- `.venv/Scripts/python.exe -m pytest -q`: 11 tests passed.
- `git status --short`: repository contains the current uncommitted/working-set files listed above.

# Next Action
- Run the full lab workflow and verify the configured MCP tools before the next session.
