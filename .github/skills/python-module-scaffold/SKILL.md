---
name: python-module-scaffold
description: Scaffold new Python modules in src/ with matching pytest unit tests in tests/ using standard validation patterns and structure checks. Use when creating a new Python feature module or utility from scratch.
---
# Python Module Scaffold Skill

Follow this workflow when creating a new module in `src/` and its test suite in `tests/`:

1. **Follow Starter Code Patterns:**
   - Base new source modules on [templates/module_example.py](templates/module_example.py).
   - Base new test suites on [templates/test_example.py](templates/test_example.py).
2. **Apply Error Rules:**
   - Check [references/error_conventions.md](references/error_conventions.md) before finalizing input validation.
3. **Verify Structure & Tests:**
   - Run the bundled validator from the workspace root:
     ```bash
     python .github/skills/python-module-scaffold/scripts/check_module.py src/<module>.py tests/test_<module>.py
     ```
   - Run `pytest -q` to confirm all tests pass.