---
name: invoice-capstone
description: Guide design, implementation, and testing of src/invoice_generator.py by composing existing src/ modules with strict validation and deterministic pytest coverage.
---

# Invoice & Receipt Generator Skill

## Existing Modules to Reuse
Inspect and reuse existing helpers in `src/` whenever applicable instead of re-implementing them:
- `src/inr_formatter.py` (`format_inr`): INR currency formatting.
- `src/gst_calculator.py`: GST tax calculations.
- `src/bill_splitter.py`: Splitting totals across participants.
- `src/currency_converter.py`: Currency conversion helpers.

## Design & Coding Rules
1. **Strict input validation:** Raise `ValueError` for invalid inputs (such as empty line items, non-positive quantities, negative unit prices, invalid split counts `< 1`, or unsupported currencies/rates).
2. **Deterministic arithmetic:** Keep calculations explicit and predictable; format INR display strings cleanly at the presentation/output boundary.
3. **Structured return value:** Return a clear dictionary or dataclass from `generate_invoice(...)` containing line items, subtotal, tax breakdown, grand total, formatted INR total, and optional per-person split.
4. **Testing:** Add thorough unit tests in `tests/test_invoice_generator.py` covering happy paths, multi-item aggregation, currency conversion, GST, split bills, and `ValueError` edge cases.