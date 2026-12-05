# U190 · `HtmlExportDownloadView.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/exports.py` (dòng 368–376)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U190_HtmlExportDownloadView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 10`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U190-WB-01 | `START → 1 → 2 → 3 → 5 → EXIT` | L369→L370 (Đúng); L371→L372 (Đúng); L373→L375 (Sai) |
| P2 | U190-WB-02 | `START → 1 → 2 → 3 → 4 → EXIT` | L369→L370 (Đúng); L371→L372 (Đúng); L373→L374 (Đúng) |
| P3 | U190-WB-03 | `START → 1 → 6 → EXIT` | L369→L376 (Sai) |
| P4 | U190-WB-04 | `START → 1 → 2 → 6 → EXIT` | L369→L370 (Đúng); L371→L376 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U190-WB-01 | P1 | cached_file=None | assert result == "async-download"; assert cache_ops == [ ("get", "schedule_export_cached_file"), ("delete", "schedule_export_cached_file"), ] | L369→L370 (Đúng); L371→L372 (Đúng); L373→L375 (Sai) | Pass |
| U190-WB-02 | P2 | Kịch bản dựng trong test: html export download view get serves existing cached file | assert result == ("served", cached_file); assert cache_ops == [("get", "schedule_export_cached_file")] | L369→L370 (Đúng); L371→L372 (Đúng); L373→L374 (Đúng) | Pass |
| U190-WB-03 | P3 | query_params={'async_id': '1'} | assert result == "async-download"; assert cache_ops == [] | L369→L376 (Sai) | Pass |
| U190-WB-04 | P4 | Kịch bản dựng trong test: html export download view get without cached id calls async download | assert result == "async-download"; assert cache_ops == [("get", "schedule_export_cached_file")] | L369→L370 (Đúng); L371→L376 (Sai) | Pass |
