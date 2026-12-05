# U037 · `SpeakerMergeForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/person/interfaces/forms/profile.py` (dòng 250–316)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U037_SpeakerMergeForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 16`, `E = 21`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U037-WB-01 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 6 → 7 → 8 → 9 → 11 → 12 → 11 → EXIT → 12 → 13 → 12 → 14 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) |
| P2 | U037-WB-02 | `START → 2 → 3 → 2 → 6 → 3 → 4 → 3 → 5 → 6 → 8 → 10 → 11 → EXIT` | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U037-WB-01 | P1 | Kịch bản dựng trong test: speaker merge form init populates diff items | assert "name" in item_names; assert "biography" in item_names; assert "email" in item_names; … (+6 assert) | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L275 (Đúng); L284→L285 (Đúng); L305→L306 (lặp); L305→thoát hàm (thoát vòng lặp); L308→L309 (Đúng); L308→L310 (Sai) | Pass |
| U037-WB-02 | P2 | Kịch bản dựng trong test: speaker merge form init omits picture and availability when empty | assert form.items == [] | L257→L258 (lặp); L257→L274 (thoát vòng lặp); L260→L261 (Đúng); L260→L263 (Sai); L274→L282 (Sai); L284→L292 (Sai); L305→thoát hàm (thoát vòng lặp) | Pass |
