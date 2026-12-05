# U373 · `TableExportView.get_queryset` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 58–64)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U373_TableExportView_get_queryset.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U373-BB-04 | Biên | số export: 0 | user không có quyền export bảng nào | view.get_queryset() | QuerySet rỗng | Đúng như kết quả mong đợi | Pass |
| U373-BB-05 | Cận biên | số export: 1 | demo có đúng 1 export hợp lệ E1 | view.get_queryset() | QuerySet chỉ có E1 | Đúng như kết quả mong đợi | Pass |
