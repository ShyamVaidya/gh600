---
name: pytest-edge-cases
description: Write and expand deterministic pytest unit tests for Python modules in src/, covering boundary values, zero/precision cases, and ValueError validation. Use when creating or updating test files under tests/.
---
# Pytest Edge-Case Workflow

When creating or updating tests in `tests/`:
1. **Valid behavior:** Test expected outputs on normal inputs.
2. **Boundary values:** Test zero, empty values, and rounding/precision boundaries.
3. **Invalid inputs:** Verify `ValueError` is raised on negative or invalid inputs using `pytest.raises(ValueError)`.
4. **Test isolation:** Use `tmp_path` or isolated fixtures rather than shared mutable state.
5. **Run suite:** Execute `pytest -q` and report exact pass/fail results.