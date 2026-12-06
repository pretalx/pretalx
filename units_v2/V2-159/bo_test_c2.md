# V2-159 · `TableSerializer.locale` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 73–79)
- Test File: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_159_TableSerializer_locale.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)
- Số ca kiểm thử thực tế: **5 ca** (mỗi ca `parametrize` tính 1 dòng)

## 1. Đường đi kiểm thử (Test Paths — ánh xạ từ cung `coverage.py` sang nút `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh C2 phủ |
|---|---|---|---|
| P1 | V2-159-WB-01 | `START → 1 → 2 → EXIT` | L75→L76 (Đúng) |
| P2 | V2-159-WB-02 | `START → 1 → 3 → 4 → EXIT` | L75→L77 (Sai); L77→L78 (Đúng) |
| P3 | V2-159-WB-03 | `START → 1 → 3 → 4 → EXIT` | L75→L77 (Sai); L77→L78 (Đúng) |
| P4 | V2-159-WB-04 | `START → 1 → 3 → 5 → EXIT` | L75→L77 (Sai); L77→L79 (Sai) |
| P5 | V2-159-WB-05 | `START → 1 → 3 → 5 → EXIT` | L75→L77 (Sai); L77→L79 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Test Function | Input | Expected Output (EO) | Covered Branches | Result |
|---|---|---|---|---|---|---|
| V2-159-WB-01 | P1 | `test_c2_l75_true_locale_in_event_locales` | obj = _obj({'locale': 'de'}, all_locales=False) | assert TableSerializer.locale.func(obj) == 'de' | L75→L76 (Đúng) | Pass |
| V2-159-WB-02 | P2 | `test_c2_l77_true_all_locales_with_none` | obj = _obj({}, all_locales=True) | assert TableSerializer.locale.func(obj) is None | L75→L77 (Sai); L77→L78 (Đúng) | Pass |
| V2-159-WB-03 | P3 | `test_c2_l77_true_all_locales_with_all_locales_constant` | obj = _obj({'locale': ALL_LOCALES}, all_locales=True) | assert TableSerializer.locale.func(obj) is None | L75→L77 (Sai); L77→L78 (Đúng) | Pass |
| V2-159-WB-04 | P4 | `test_c2_l77_false_all_locales_disabled` | obj = _obj({'locale': ALL_LOCALES}, all_locales=False) | assert TableSerializer.locale.func(obj) == 'en' | L75→L77 (Sai); L77→L79 (Sai) | Pass |
| V2-159-WB-05 | P5 | `test_c2_l77_false_unknown_locale` | obj = _obj({'locale': 'vi'}, all_locales=True) | assert TableSerializer.locale.func(obj) == 'en' | L75→L77 (Sai); L77→L79 (Sai) | Pass |
