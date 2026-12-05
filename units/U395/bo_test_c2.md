# U395 · `_locale_choices` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 406–411)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U395_locale_choices.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U395-WB-01 | `START → 1 → EXIT` | for code, name in bound.event.named_content_local… = lặp; for code, name in bound.event.named_content_local… = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U395-WB-01 | P1 | named_locales=[('en', 'English'), ('de', 'German')]; counts={'en': 3} | expected=[('en', 3), ('de', 0)] ¦ assert [(c.value, c.count) for c in choices] == expected | for code, name in bound.event.named_content_local… = lặp; for code, name in bound.event.named_content_local… = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
