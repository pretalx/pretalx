# U228 · `AvailabilitiesField._parse_availabilities_json` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/fields.py` (dòng 574–598)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U228_AvailabilitiesField__parse_availabilities_json.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U228-BB-07 | Biên | len: 0 | - | '{"availabilities": []}' | trả [] | Đúng như kết quả mong đợi | Pass |
| U228-BB-08 | Cận biên | len: 1 | - | '{"availabilities": [{"start":"2024-01-01T10:00","end":"2024-01-01T12:00"}]}' | trả list 1 dict giữ nguyên | Đúng như kết quả mong đợi | Pass |
