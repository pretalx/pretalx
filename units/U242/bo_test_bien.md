# U242 · `_validate_safe_extra_context` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 124–139)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U242_validate_safe_extra_context.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U242-BB-05 | Biên | 0 phần tử | - | None và {} | Return None, không lỗi | Đúng như kết quả mong đợi | Pass |
| U242-BB-06 | Biên | 1 phần tử hợp lệ | - | {'a': Decimal('1.5')} | Không lỗi | Đúng như kết quả mong đợi | Pass |
| U242-BB-07 | Cận biên | 2 phần tử, phần tử 2 sai | - | {'a': mark_safe('x'), 'b': 'plain'} | TypeError chứa "safe_extra_context['b']" và "got 'str'" | Đúng như kết quả mong đợi | Pass |
