# U016 · `TablePreferencesForm.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/tables.py` (dòng 25–90)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U016_TablePreferencesForm___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 19`, `E = 25`, `V(G) = 8`, `C2 = 14/14 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U016-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 12 → 5 → 6 → 5 → 7 → 8 → 7 → 9 → 10 → 4 → 10 → 11 → 12 → 13 → 14 → 16 → EXIT` | L28→L31 (Sai); L44→L45 (lặp); L44→L61 (thoát vòng lặp); L45→L46 (Đúng); L45→L47 (Sai); L53→L54 (Đúng); L53→L56 (Sai); L57→L44 (Sai); L57→L58 (Đúng); L61→L62 (Đúng); L66→L69 (Sai) |
| P2 | U016-WB-02 | `START → 1 → 3 → 4 → 5 → 4 → 12 → 5 → 7 → 8 → 7 → 9 → 10 → 4 → 10 → 11 → 12 → 14 → 15 → EXIT` | L28→L31 (Sai); L44→L45 (lặp); L44→L61 (thoát vòng lặp); L45→L47 (Sai); L53→L54 (Đúng); L53→L56 (Sai); L57→L44 (Sai); L57→L58 (Đúng); L61→L64 (Sai); L66→L67 (Đúng) |
| P3 | U016-WB-03 | `START → 1 → 2 → EXIT` | L28→L29 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U016-WB-01 | P1 | Kịch bản dựng trong test: table preferences form init with selected ordering and meta defaults | assert [c["name"] for c in form.shown_columns] == ["count", "title"]; assert [c["name"] for c in form.hidden_columns] == [ "notes", "c1", "c2", "c3", "c4", ]; assert [c["name"] for c in form.sort_choices] == sorted( ["title", "count", "c1", "c2", "c3", "c4"], key=lambda n: columns[n].verbose_name, … | L28→L31 (Sai); L44→L45 (lặp); L44→L61 (thoát vòng lặp); L45→L46 (Đúng); L45→L47 (Sai); L53→L54 (Đúng); L53→L56 (Sai); L57→L44 (Sai); L57→L58 (Đúng); L61→L62 (Đúng); L66→L69 (Sai) | Pass |
| U016-WB-02 | P2 | Kịch bản dựng trong test: table preferences form init without selected or ordering falls back | assert [c["name"] for c in form.shown_columns] == ["title"]; assert [c["name"] for c in form.hidden_columns] == ["hidden_col"]; assert form.sort_levels == [ {"column": "title", "direction": "asc", "numeric": False} ]; … (+1 assert) | L28→L31 (Sai); L44→L45 (lặp); L44→L61 (thoát vòng lặp); L45→L47 (Sai); L53→L54 (Đúng); L53→L56 (Sai); L57→L44 (Sai); L57→L58 (Đúng); L61→L64 (Sai); L66→L67 (Đúng) | Pass |
| U016-WB-03 | P3 | Kịch bản dựng trong test: table preferences form requires table | ném ValueError | L28→L29 (Đúng) | Pass |
