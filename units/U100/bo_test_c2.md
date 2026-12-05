# U100 · `get_all_talk_warnings` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/warnings.py` (dòng 171–236)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U100_get_all_talk_warnings.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 17`, `E = 22`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U100-WB-01 | `START → 1 → 2 → 3 → 4 → 3 → 5 → 6 → 7 → 6 → 8 → 12 → 13 → 12 → 15 → 13 → 12 → 13 → 14 → EXIT` | L188→L189 (Đúng); L190→L191 (Đúng); L190→L192 (Sai); L203→L204 (Đúng); L214→L215 (Đúng); L214→L217 (Sai); L225→L226 (lặp); L225→L236 (thoát vòng lặp); L234→L225 (Sai); L234→L235 (Đúng) |
| P2 | U100-WB-02 | `START → 1 → 3 → 5 → 10 → 12 → 15 → EXIT` | L188→L190 (Sai); L190→L192 (Sai); L203→L223 (Sai); L225→L236 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U100-WB-01 | P1 | Kịch bản dựng trong test: full scan and filtered scan | assert list(full_result.keys()) == [talk_with_warning]; assert full_result[talk_with_warning][0]["type"] == "room_overlap"; assert list(filtered_result.keys()) == [talk_with_warning] | L188→L189 (Đúng); L190→L191 (Đúng); L190→L192 (Sai); L203→L204 (Đúng); L214→L215 (Đúng); L214→L217 (Sai); L225→L226 (lặp); L225→L236 (thoát vòng lặp); L234→L225 (Sai); L234→L235 (Đúng) | Pass |
| U100-WB-02 | P2 | Kịch bản dựng trong test: empty talks | assert warnings_domain.get_all_talk_warnings(schedule) == {} | L188→L190 (Sai); L190→L192 (Sai); L203→L223 (Sai); L225→L236 (thoát vòng lặp) | Pass |
