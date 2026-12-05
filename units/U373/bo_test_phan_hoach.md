# U373 · `TableExportView.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 58–64)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U373_TableExportView_get_queryset.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| bảng export user dùng được | P1: bảng thuộc usable_export_tables; P2: bảng không được phép | - | không có biên số – chỉ phân hoạch |
| Input [self] → event của TableExport | P1: event hiện tại; P2: event khác | - | số export hợp lệ: 0, 1 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U373-BB-01 | bảng export user dùng được: P1; event của TableExport: P1 | event demo có export E1, E3 table='SubmissionTable' (user được phép) | view.get_queryset() | Chứa E1 và E3 | Đúng như kết quả mong đợi | Pass |
| U373-BB-02 | bảng export user dùng được: P2 | event demo có export E2 table='SpeakerTable' (user không có quyền) và E1 SubmissionTable | view.get_queryset() | Chỉ chứa E1, không chứa E2 | Đúng như kết quả mong đợi | Pass |
| U373-BB-03 | event của TableExport: P2 | event khác có export SubmissionTable E9; demo có E1 | view.get_queryset() | Chỉ chứa E1, không chứa E9 | Đúng như kết quả mong đợi | Pass |
