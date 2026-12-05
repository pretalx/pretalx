# V2-049 · `AvailabilitiesField.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 643–667)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_049_AvailabilitiesField_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-049-BB-07 | Biên | `value` là `list` độ dài 0 (`[]`), `required=False` | `required=False` | `value=[]` | Trả về `[]` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-08 | Biên | `value` là `list` độ dài 0 (`[]`), `required=True` | `required=True` | `value=[]` | Ném `ValidationError` (`code="required_availability"`) | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-09 | Cận biên | `value` là `list` độ dài 1 | `required=True` | `value=[{"start": "s1", "end": "e1"}]` | Trả về 1 `Availability` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-10 | Cận biên | `value` là `list` độ dài 2 | `required=True` | `value=[{"start": "s1", "end": "e1"}, {"start": "s2", "end": "e2"}]` | Trả về 2 `Availability` | Đúng như kết quả mong đợi | Pass |
| V2-049-BB-11 | Biên | `value` là chuỗi rỗng `""` (độ dài 0), `required=False` | `required=False` | `value=""` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
