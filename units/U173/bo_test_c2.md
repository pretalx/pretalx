# U173 · `UserEventPreferences._retrieve_parent` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/models/preferences.py` (dòng 46–71)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U173_UserEventPreferences__retrieve_parent.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 14`, `E = 18`, `V(G) = 6`, `C2 = 10/10 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U173-WB-01 | `START → 2 → 3 → 2 → 12 → 3 → 5 → 9 → 10 → EXIT` | L56→L57 (lặp); L56→L71 (thoát vòng lặp); L57→L59 (Sai); L59→L66 (Sai); L66→L67 (Đúng) |
| P2 | U173-WB-02 | `START → 2 → 3 → 4 → 3 → 5 → 6 → 7 → EXIT` | L56→L57 (lặp); L57→L58 (Đúng); L57→L59 (Sai); L59→L60 (Đúng); L60→L61 (Đúng) |
| P3 | U173-WB-03 | `START → 2 → 3 → 5 → 6 → 8 → EXIT` | L56→L57 (lặp); L57→L59 (Sai); L59→L60 (Đúng); L60→L65 (Sai) |
| P4 | U173-WB-04 | `START → 2 → 3 → 5 → 9 → 11 → EXIT` | L56→L57 (lặp); L57→L59 (Sai); L59→L66 (Sai); L66→L69 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U173-WB-01 | P1 | Kịch bản dựng trong test: creates missing intermediate dicts when create true | assert parent is data["a"]["b"]; assert key == "c" | L56→L57 (lặp); L56→L71 (thoát vòng lặp); L57→L59 (Sai); L59→L66 (Sai); L66→L67 (Đúng) | Pass |
| U173-WB-02 | P2 | Kịch bản dựng trong test: raises type error for leaf node with create | ném TypeError | L56→L57 (lặp); L57→L58 (Đúng); L57→L59 (Sai); L59→L60 (Đúng); L60→L61 (Đúng) | Pass |
| U173-WB-03 | P3 | Kịch bản dựng trong test: returns none for leaf node without create | assert parent is None; assert key == "b" | L56→L57 (lặp); L57→L59 (Sai); L59→L60 (Đúng); L60→L65 (Sai) | Pass |
| U173-WB-04 | P4 | Kịch bản dựng trong test: returns none for missing intermediate without create | assert parent is None; assert key == "c" | L56→L57 (lặp); L57→L59 (Sai); L59→L66 (Sai); L66→L69 (Sai) | Pass |
