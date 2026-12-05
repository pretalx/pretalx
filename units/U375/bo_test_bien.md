# U375 · `ExportDownloadMixin.get_async_download_filename` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 205–210)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U375_ExportDownloadMixin_get_async_download_filename.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U375-BB-03 | Biên | thời điểm: 00:00:00 Berlin | tz 'Europe/Berlin'; mock now 2026-12-03 23:00:00 UTC | get_async_download_filename() | timestamp '2026-12-04_00-00' (theo giờ event, không phải UTC) | Đúng như kết quả mong đợi | Pass |
| U375-BB-04 | Cận biên | thời điểm: 23:59:59 Berlin | tz 'Europe/Berlin'; mock now 2026-12-03 22:59:59 UTC | get_async_download_filename() | timestamp '2026-12-03_23-59' | Đúng như kết quả mong đợi | Pass |
