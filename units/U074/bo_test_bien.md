# U074 · `XLSXSerializer.format_value` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/export.py` (dòng 226–247)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U074_XLSXSerializer_format_value.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U074-BB-09 | Biên | năm: 1900 | - | date(1900,1,1) | date(1900,1,1) (giữ nguyên kiểu date) | Đúng như kết quả mong đợi | Pass |
| U074-BB-10 | Cận biên | năm: 1899 | - | date(1899,12,31) | '1899-12-31' (chuỗi) | Đúng như kết quả mong đợi | Pass |
| U074-BB-11 | Cận biên | năm: 1901 | - | date(1901,1,1) | date(1901,1,1) | Đúng như kết quả mong đợi | Pass |
