# U007 · `form_media` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/templatetags/form_media.py` (dòng 33–93)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U007_form_media.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 33`, `E = 48`, `V(G) = 17`, `C2 = 32/32 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U007-WB-01 | `START → 1 → 3 → 4 → 5 → 4 → 8 → 9 → 8 → 10 → 11 → 10 → 12 → 4 → 12 → 13 → 4 → 13 → 14 → 15 → 14 → 18 → 15 → 4 → 15 → 16 → 15 → 16 → 17 → 19 → 27 → 29 → 31 → EXIT` | L41→L43 (Sai); L47→L49 (Đúng); L47→L56 (Sai); L56→L57 (Đúng); L56→L58 (Sai); L58→L59 (Đúng); L58→L60 (Sai); L60→L46 (Sai); L60→L61 (Đúng); L62→L46 (Sai); L62→L63 (Đúng); L63→L66 (Đúng); L63→L72 (Sai); L66→L46 (thoát vòng lặp); L66→L67 (lặp); L67→L66 (Sai); L67→L68 (Đúng); L75→L87 (Sai); L87→L91 (Sai); L91→L93 (Sai) |
| P2 | U007-WB-02 | `START → 1 → 3 → 4 → 8 → 10 → 12 → 4 → 19 → 20 → 21 → 22 → 23 → 24 → 25 → 26 → 27 → 28 → 29 → 30 → EXIT` | L41→L43 (Sai); L47→L56 (Sai); L56→L58 (Sai); L58→L60 (Sai); L60→L46 (Sai); L75→L76 (Đúng); L79→L80 (Đúng); L81→L82 (Đúng); L83→L84 (Đúng); L85→L86 (Đúng); L87→L88 (Đúng); L91→L92 (Đúng) |
| P3 | U007-WB-03 | `START → 1 → 3 → 4 → 8 → 10 → 12 → 4 → 19 → 20 → 22 → 23 → 22 → 27 → 23 → 25 → 27 → 29 → 31 → EXIT` | L41→L43 (Sai); L47→L56 (Sai); L56→L58 (Sai); L58→L60 (Sai); L60→L46 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L81→L82 (Đúng); L81→L87 (Sai); L83→L85 (Sai); L85→L87 (Sai); L87→L91 (Sai); L91→L93 (Sai) |
| P4 | U007-WB-04 | `START → 1 → 2 → EXIT` | L41→L42 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U007-WB-01 | P1 | Kịch bản dựng trong test: collects formsets forms media and lists | assert str(DEFAULT_FORM_MEDIA._js[0]) in js_paths; assert str(DEFAULT_FORMSET_MEDIA._js[0]) in js_paths; assert any("sample/form.js" in path for path in js_paths); … (+2 assert) | L41→L43 (Sai); L47→L49 (Đúng); L47→L56 (Sai); L56→L57 (Đúng); L56→L58 (Sai); L58→L59 (Đúng); L58→L60 (Sai); L60→L46 (Sai); L60→L61 (Đúng); L62→L46 (Sai); L62→L63 (Đúng); L63→L66 (Đúng); L63→L72 (Sai); L66→L46 (thoát vòng lặp); L66→L67 (lặp); L67→L66 (Sai); L67→L68 (Đúng); L75→L87 (Sai); L87→L91 (Sai); L91→L93 (Sai) | Pass |
| U007-WB-02 | P2 | Kịch bản dựng trong test: table media with filterset config export and extras | assert str(FILTER_MEDIA._js[0]) in js_paths; assert str(DEFAULT_TABLE_MEDIA._js[0]) in js_paths; assert any("sample/form.js" in path for path in js_paths); … (+6 assert) | L41→L43 (Sai); L47→L56 (Sai); L56→L58 (Sai); L58→L60 (Sai); L60→L46 (Sai); L75→L76 (Đúng); L79→L80 (Đúng); L81→L82 (Đúng); L83→L84 (Đúng); L85→L86 (Đúng); L87→L88 (Đúng); L91→L92 (Đúng) | Pass |
| U007-WB-03 | P3 | Kịch bản dựng trong test: table media without table or optional features | assert res_no_table._js == []; assert str(DEFAULT_TABLE_MEDIA._js[0]) in [str(j) for j in res_plain._js]; assert str(FILTER_MEDIA._js[0]) not in [str(j) for j in res_plain._js] | L41→L43 (Sai); L47→L56 (Sai); L56→L58 (Sai); L58→L60 (Sai); L60→L46 (Sai); L75→L76 (Đúng); L79→L81 (Sai); L81→L82 (Đúng); L81→L87 (Sai); L83→L85 (Sai); L85→L87 (Sai); L87→L91 (Sai); L91→L93 (Sai) | Pass |
| U007-WB-04 | P4 | Kịch bản dựng trong test: is noop when already rendered | assert form_media(context, always_base=True) == "" | L41→L42 (Đúng) | Pass |
