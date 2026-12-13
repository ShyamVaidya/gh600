# Error & Type Conventions
- Raise `ValueError` (never `AssertionError` or generic `Exception`) for invalid domain values.
- Annotate all public function parameters and return types.
- Keep `src/` functions pure (no `print()` or interactive `input()` calls).