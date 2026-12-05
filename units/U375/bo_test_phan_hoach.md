# U375 · `ExportDownloadMixin.get_async_download_filename` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 205–210)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U375_ExportDownloadMixin_get_async_download_filename.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| slugify(get_export_name()) | P1: khác rỗng; P2: rỗng (tên '' hoặc toàn ký tự đặc biệt) -> 'export' | - | không có biên số – chỉ phân hoạch |
| thời điểm now() theo event.tz | P1: thời điểm bất kỳ -> định dạng '%Y-%m-%d_%H-%M' | - | quanh nửa đêm giờ event: 23:59:59, 00:00:00 (Europe/Berlin) |
| serializer.extension | P1: 'csv'/'json'/... | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U375-BB-01 | slugify(get_export_name()): P1; thời điểm now() theo event.tz: P1; serializer.extension: P1 | event slug 'demo', tz 'UTC'; get_export_name()='Sessions list'; extension 'csv'; mock now 2026-12-03 14:05:30 UTC | get_async_download_filename() | 'demo_sessions-list_2026-12-03_14-05.csv' | Đúng như kết quả mong đợi | Pass |
| U375-BB-02 | slugify(get_export_name()): P2 | như trên nhưng get_export_name()='!!!' | get_async_download_filename() | 'demo_export_2026-12-03_14-05.csv' | Đúng như kết quả mong đợi | Pass |
