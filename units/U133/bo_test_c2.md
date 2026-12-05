# U133 · `_remap_filter` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/receivers.py` (dòng 65–83)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U133_remap_filter.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 15`, `E = 20`, `V(G) = 7`, `C2 = 12/12 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U133-WB-01 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 12 → EXIT` | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L79 (Sai); L80→L82 (Sai) |
| P2 | U133-WB-02 | `START → 1 → 3 → 5 → 7 → 8 → 9 → EXIT` | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L78 (Đúng) |
| P3 | U133-WB-03 | `START → 1 → 3 → 5 → 7 → 13 → EXIT` | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L83 (Sai) |
| P4 | U133-WB-04 | `START → 1 → 3 → 4 → EXIT` | L69→L71 (Sai); L71→L72 (Đúng) |
| P5 | U133-WB-05 | `START → 1 → 3 → 5 → 6 → EXIT` | L69→L71 (Sai); L71→L73 (Sai); L73→L74 (Đúng) |
| P6 | U133-WB-06 | `START → 1 → 2 → EXIT` | L69→L70 (Đúng) |
| P7 | U133-WB-07 | `START → 1 → 3 → 5 → 7 → 8 → 10 → 11 → EXIT` | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L79 (Sai); L80→L81 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U133-WB-01 | P1 | param='question_4'; values=['100', 'text-val', '999'] | expected=('question_40', ['400', 'text-val']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L79 (Sai); L80→L82 (Sai) | Pass |
| U133-WB-02 | P2 | param='question_999'; values=['1'] | expected=(None, []) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L78 (Đúng) | Pass |
| U133-WB-03 | P3 | param='state'; values=['accepted', 'confirmed'] | expected=('state', ['accepted', 'confirmed']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L83 (Sai) | Pass |
| U133-WB-04 | P4 | param='submission_type'; values=[2] | expected=('submission_type', ['20']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L72 (Đúng) | Pass |
| U133-WB-05 | P5 | param='tags'; values=[3] | expected=('tags', ['30']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L71 (Sai); L71→L73 (Sai); L73→L74 (Đúng) | Pass |
| U133-WB-06 | P6 | param='track'; values=[1, 'bad', 99] | expected=('track', ['10']) ¦ assert _remap_filter(param, values, **_maps()) == expected | L69→L70 (Đúng) | Pass |
| U133-WB-07 | P7 | Kịch bản dựng trong test: question without options returns raw values | assert _remap_filter("question_4", [100, "abc"], **maps) == ( "question_40", ["100", "abc"], ) | L69→L71 (Sai); L71→L73 (Sai); L73→L75 (Sai); L75→L76 (Đúng); L77→L79 (Sai); L80→L81 (Đúng) | Pass |
