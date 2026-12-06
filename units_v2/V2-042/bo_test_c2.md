# V2-042 · `ScheduleView.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 143–172)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_042_ScheduleView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-042-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 11 → 9 → 8 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) |
| P2 | V2-042-WB-02 | `START → 1 → 3 → 4 → EXIT` | L151→L155 (Sai); L155→L156 (Đúng) |
| P3 | V2-042-WB-03 | `START → 1 → 3 → 5 → 7 → 8 → 9 → 8 → 9 → 10 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) |
| P4 | V2-042-WB-04 | `START → 1 → 2 → EXIT` | L151→L152 (Đúng) |
| P5 | V2-042-WB-05 | `START → 1 → 3 → 5 → 6 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function / Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|
| V2-042-WB-01 | P1 | `test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-application/octet-stream]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_042_ScheduleView_get.py` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) | Pass |
| V2-042-WB-02 | P2 | `test_schedule_view_get_delegates_to_super_for_export_html_or_fallback[False-text/html]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_042_ScheduleView_get.py` | L151→L155 (Sai); L155→L156 (Đúng) | Pass |
| V2-042-WB-03 | P3 | `test_schedule_view_get_redirects_for_export_accept_headers[application/json-https://example.com/schedule.json]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_042_ScheduleView_get.py` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) | Pass |
| V2-042-WB-04 | P4 | `test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[ */* ]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_042_ScheduleView_get.py` | L151→L152 (Đúng) | Pass |
| V2-042-WB-05 | P5 | `test_schedule_view_get_returns_text_for_empty_wildcard_or_plain_accept[text/plain]` | Thực thi thành công nhánh đích và khớp assertion trong `test_V2_042_ScheduleView_get.py` | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) | Pass |
