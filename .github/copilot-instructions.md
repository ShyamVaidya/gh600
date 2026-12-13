# Python Project Standards

## Layout & Tooling
- Put application modules inside `src/` and unit tests inside `tests/`.
- Target Python 3.11+ using built-in type hints (e.g., `list[str]`, `dict[str, float]`, `float | None`).

## Code & Testing Rules
- Include type annotations on all public functions and return types.
- Write clear docstrings (summary, `Args:`, `Returns:`) on public functions and classes.
- Never use `print()` inside `src/`; raise explicit exceptions (such as `ValueError`) on invalid inputs.
- Add `pytest` tests in `tests/test_<module>.py` for every module and run `pytest` to verify before finishing.
- locally always run in a virtual environment (venv) 