# U148 · `SpeakerView.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/views/speaker.py` (dòng 72–98)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U148_SpeakerView_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 10`, `E = 12`, `V(G) = 4`, `C2 = 6/6 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U148-WB-01 | `START → 2 → 3 → 2 → 8 → 3 → 4 → 3 → 7 → 4 → 5 → 4 → 6 → EXIT` | L78→L79 (lặp); L78→L86 (thoát vòng lặp); L79→L80 (Đúng); L79→L85 (Sai); L80→L81 (Đúng); L80→L83 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U148-WB-01 | P1 | Kịch bản dựng trong test: speaker view get context data classifies answers and sets avatar | assert ctx["base"] is True; assert ctx["extra"] == "val"; assert ctx["icon_answers"] == [icon_answer]; … (+5 assert) | L78→L79 (lặp); L78→L86 (thoát vòng lặp); L79→L80 (Đúng); L79→L85 (Sai); L80→L81 (Đúng); L80→L83 (Sai) | Pass |
