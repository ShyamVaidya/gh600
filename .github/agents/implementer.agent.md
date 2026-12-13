---
name: Implementer
description: Implements approved plans in src/ and tests/ and verifies behavior with pytest.
tools: ["read", "search", "edit", "execute"]
user-invocable: true
skills: ["pytest-edge-cases"]
---
# Implementer Rules
Implement only what was approved in the plan:
- Place application code in `src/` and unit tests in `tests/`.
- Raise `ValueError` on invalid inputs and run `pytest` to verify.