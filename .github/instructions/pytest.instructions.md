---
applyTo: "tests/**/*.py"
description: This file describes the pytest code style for the project. 
---
# Pytest Code Style
# Pytest Standards
- Use `@pytest.mark.parametrize` whenever testing 3 or more input/output cases.
- Every test function name must follow `test_<function>_<scenario>_<expected>`.
- Never use bare `assert True`; assert concrete values or `pytest.raises(...)`.