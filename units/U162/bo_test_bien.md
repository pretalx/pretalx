# U162 · `OrgaTableMixin.get_table_pagination` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/generic.py` (dòng 712–728)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U162_OrgaTableMixin_get_table_pagination.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U162-BB-07 | Biên | GET page_size: 1 | user đăng nhập | GET ?page_size=1 | Preferences lưu 1 | Đúng như kết quả mong đợi | Pass |
| U162-BB-08 | Biên | GET page_size: 250 | user đăng nhập | GET ?page_size=250 | Preferences lưu 250 | Đúng như kết quả mong đợi | Pass |
| U162-BB-09 | Cận biên | GET page_size: 0 | user đăng nhập | GET ?page_size=0 | Không lưu preferences; trả dict super | Đúng như kết quả mong đợi | Pass |
| U162-BB-10 | Cận biên | GET page_size: 251 | user đăng nhập | GET ?page_size=251 | Preferences lưu giá trị 250 | Đúng như kết quả mong đợi | Pass |
