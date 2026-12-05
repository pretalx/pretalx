# U010 · `change_row` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/history.py` (dòng 64–141)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U010_change_row.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 29`, `E = 39`, `V(G) = 13`, `C2 = 24/24 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U010-WB-01 | `START → 2 → 3 → 4 → 5 → 6 → 8 → 10 → 12 → 14 → 16 → 17 → 18 → 17 → 19 → 20 → 19 → 21 → 22 → 23 → 22 → 24 → EXIT` | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L104 (Sai); L104→L105 (Đúng); L105→L106 (Đúng); L105→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai); L114→L115 (lặp); L114→L128 (thoát vòng lặp) |
| P2 | U010-WB-02 | `START → 2 → 3 → 4 → 5 → 6 → 8 → 10 → 12 → 14 → 16 → 25 → 26 → 25 → 27 → EXIT` | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L104 (Sai); L104→L132 (Sai); L136→L137 (Đúng); L136→L141 (Sai) |
| P3 | U010-WB-03 | `START → 2 → 3 → 2 → 4 → 5 → 4 → 6 → 7 → EXIT` | L75→L76 (Đúng); L75→L77 (Sai); L77→L78 (Đúng); L77→L80 (Sai); L87→L88 (Đúng) |
| P4 | U010-WB-04 | `START → 2 → 3 → 4 → 5 → 6 → 8 → 9 → EXIT` | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L93 (Đúng) |
| P5 | U010-WB-05 | `START → 2 → 3 → 2 → 4 → 5 → 6 → 8 → 10 → 11 → EXIT` | L75→L76 (Đúng); L75→L77 (Sai); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L96 (Đúng) |
| P6 | U010-WB-06 | `START → 2 → 3 → 4 → 5 → 6 → 8 → 10 → 12 → 13 → EXIT` | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L99 (Đúng) |
| P7 | U010-WB-07 | `START → 2 → 3 → 4 → 5 → 6 → 8 → 10 → 12 → 14 → 15 → EXIT` | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L102 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U010-WB-01 | P1 | Kịch bản dựng trong test: localized dict diffs | assert len(res_single["rows"]) == 1; assert res_single["rows"][0]["language"] == "en"; assert res_single["rows"][0]["old"] == "Hello"; … (+5 assert) | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L104 (Sai); L104→L105 (Đúng); L105→L106 (Đúng); L105→L108 (Sai); L108→L109 (Đúng); L108→L112 (Sai); L114→L115 (lặp); L114→L128 (thoát vòng lặp) | Pass |
| U010-WB-02 | P2 | Kịch bản dựng trong test: default and file field diffs | assert res_text["rows"][0]["preformatted"] is False; assert res_text["rows"][0]["diff_data"] is not None; assert res_file["rows"][0]["preformatted"] is True; … (+1 assert) | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L104 (Sai); L104→L132 (Sai); L136→L137 (Đúng); L136→L141 (Sai) | Pass |
| U010-WB-03 | P3 | Kịch bản dựng trong test: label resolution and explicit display | assert res_question["rows"][0]["label"] == "favorite color?"; assert res_question["rows"][0]["old"] == "Red"; assert res_question["rows"][0]["new"] == "b"; … (+3 assert) | L75→L76 (Đúng); L75→L77 (Sai); L77→L78 (Đúng); L77→L80 (Sai); L87→L88 (Đúng) | Pass |
| U010-WB-04 | P4 | change={'field': <django.db.models.fields.BooleanField>, 'old': True, 'new': False} | assert row["old"] == expected_old; assert row["new"] == expected_new | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L93 (Đúng) | Pass |
| U010-WB-05 | P5 | Kịch bản dựng trong test: choices from change and form field | assert res_dict["rows"][0]["old"] == "Alpha"; assert res_dict["rows"][0]["new"] == "Beta"; assert res_form["rows"][0]["old"] == "One"; … (+1 assert) | L75→L76 (Đúng); L75→L77 (Sai); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L96 (Đúng) | Pass |
| U010-WB-06 | P6 | Kịch bản dựng trong test: list and tuple values | assert res["rows"][0]["old"] == "a, b"; assert res["rows"][0]["new"] == "c" | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L99 (Đúng) | Pass |
| U010-WB-07 | P7 | Kịch bản dựng trong test: model get display | assert res["rows"][0]["old"] == "Display:draft"; assert res["rows"][0]["new"] == "Display:live" | L75→L76 (Đúng); L77→L78 (Đúng); L87→L90 (Sai); L90→L95 (Sai); L95→L98 (Sai); L98→L101 (Sai); L101→L102 (Đúng) | Pass |
