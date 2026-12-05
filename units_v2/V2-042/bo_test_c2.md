# U102 · `ScheduleView.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/schedule.py` (dòng 143–172)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U102_ScheduleView_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 17`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U102-WB-01 | `START → 2 → 4 → 6 → 8 → 9 → 10 → 9 → 12 → 10 → 9 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) |
| P2 | U102-WB-02 | `START → 2 → 4 → 5 → EXIT` | L151→L155 (Sai); L155→L156 (Đúng) |
| P3 | U102-WB-03 | `START → 2 → 4 → 6 → 8 → 9 → 10 → 9 → 10 → 11 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) |
| P4 | U102-WB-04 | `START → 2 → 3 → EXIT` | L151→L152 (Đúng) |
| P5 | U102-WB-05 | `START → 2 → 4 → 6 → 7 → EXIT` | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U102-WB-01 | P1 | is_html_export=False; accept_header='application/octet-stream' | assert result == "html-response"; assert calls == [("html", {"page": "1"})] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L165→L172 (thoát vòng lặp); L166→L165 (Sai) | Pass |
| U102-WB-02 | P2 | is_html_export=False; accept_header='text/html' | assert result == "html-response"; assert calls == [("html", {"page": "1"})] | L151→L155 (Sai); L155→L156 (Đúng) | Pass |
| U102-WB-03 | P3 | accept_header='application/json' | expected_url='https://example.com/schedule.json' ¦ assert response.status_code == 303; assert response["Location"] == expected_url; assert calls == [] | L151→L155 (Sai); L155→L158 (Sai); L158→L161 (Sai); L165→L166 (lặp); L166→L165 (Sai); L166→L167 (Đúng) | Pass |
| U102-WB-04 | P4 | accept_header=' */* ' | assert result == "text-response"; assert calls == [("text", {"version": "v1"})] | L151→L152 (Đúng) | Pass |
| U102-WB-05 | P5 | accept_header='text/plain' | assert result == "text-response"; assert calls == [("text", {"version": "v1"})] | L151→L155 (Sai); L155→L158 (Sai); L158→L159 (Đúng) | Pass |
