# U032 · `LogMixin.log_action` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/models/mixins.py` (dòng 71–120)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U032_LogMixin_log_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 23`, `E = 32`, `V(G) = 11`, `C2 = 20/20 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U032-WB-01 | `START → 1 → 3 → 4 → 5 → 8 → 10 → 11 → 12 → 14 → 15 → 17 → 18 → 17 → 20 → 18 → 17 → EXIT` | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L98 (Sai); L98→L99 (Đúng); L99→L100 (Đúng); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) |
| P2 | U032-WB-02 | `START → 1 → 3 → 7 → 8 → 10 → 11 → 13 → 14 → 15 → 17 → 18 → 17 → 20 → 18 → 17 → 18 → 19 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L99 (Đúng); L99→L101 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai); L109→L110 (Đúng) |
| P3 | U032-WB-03 | `START → 1 → 3 → 7 → 14 → 15 → 16 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L103→L104 (Đúng); L104→L105 (Đúng) |
| P4 | U032-WB-04 | `START → 1 → 3 → 4 → 6 → EXIT` | L81→L84 (Sai); L84→L85 (Đúng); L85→L88 (Sai) |
| P5 | U032-WB-05 | `START → 1 → 3 → 4 → 5 → 8 → 9 → EXIT` | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L97 (Đúng) |
| P6 | U032-WB-06 | `START → 1 → 2 → EXIT` | L81→L82 (Đúng) |
| P7 | U032-WB-07 | `START → 1 → 3 → 7 → 8 → 10 → 14 → 15 → 17 → 18 → 17 → 20 → 18 → 17 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L103 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) |
| P8 | U032-WB-08 | `START → 1 → 3 → 7 → 14 → 21 → EXIT` | L81→L84 (Sai); L84→L90 (Sai); L103→L113 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U032-WB-01 | P1 | Kịch bản dựng trong test: creates log with changes when data is none | assert result == "log-entry"; assert len(created) == 1; assert created[0]["action_type"] == "dummy.item.update"; … (+3 assert) | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L98 (Sai); L98→L99 (Đúng); L99→L100 (Đúng); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) | Pass |
| U032-WB-02 | P2 | Kịch bản dựng trong test: merges changes into existing data and masks sensitive keys | assert created[0]["action_type"] == "custom.action"; assert created[0]["content_object"] is content; assert created[0]["data"] == { "password": "********", "empty_secret": "", "note": "ok", "changes": {"title": ["a", "b"]}, } | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L99 (Đúng); L99→L101 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai); L109→L110 (Đúng) | Pass |
| U032-WB-03 | P3 | Kịch bản dựng trong test: raises type error for non dict data | ném TypeError | L81→L84 (Sai); L84→L90 (Sai); L103→L104 (Đúng); L104→L105 (Đúng) | Pass |
| U032-WB-04 | P4 | Kịch bản dựng trong test: returns early for relative action without prefix | assert obj.log_action(".create") is None; assert created == [] | L81→L84 (Sai); L84→L85 (Đúng); L85→L88 (Sai) | Pass |
| U032-WB-05 | P5 | Kịch bản dựng trong test: returns early when diff has no changes and no data | assert obj.log_action(".update", old_data={"a": 1}, new_data={"a": 1}) is None; assert created == [] | L81→L84 (Sai); L84→L85 (Đúng); L85→L86 (Đúng); L96→L97 (Đúng) | Pass |
| U032-WB-06 | P6 | adding=False; pk=None | assert obj.log_action("dummy.create") is None; assert created == [] | L81→L82 (Đúng) | Pass |
| U032-WB-07 | P7 | Kịch bản dựng trong test: with empty changes and truthy data skips changes key | assert created[0]["data"] == {"note": "kept"} | L81→L84 (Sai); L84→L90 (Sai); L96→L98 (Sai); L98→L103 (Sai); L103→L104 (Đúng); L104→L108 (Sai); L108→L109 (lặp); L108→L111 (thoát vòng lặp); L109→L108 (Sai) | Pass |
| U032-WB-08 | P8 | Kịch bản dựng trong test: without data or diff creates log with none data | assert result == "log-entry"; assert created[0]["data"] is None | L81→L84 (Sai); L84→L90 (Sai); L103→L113 (Sai) | Pass |
