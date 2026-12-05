# U117 · `EventMiddleware._select_locale` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/event.py` (dòng 269–294)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U117_EventMiddleware__select_locale.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 8`, `E = 9`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U117-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L287→L288 (Đúng); L287→L289 (Sai); L289→L290 (Đúng); L289→L292 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U117-WB-01 | P1 | Kịch bản dựng trong test: event user default and invalid timezone | assert req.LANGUAGE_CODE == settings.LANGUAGE_CODE; assert req.timezone == "Europe/Berlin"; assert req.timezone == "America/New_York"; … (+2 assert) | L287→L288 (Đúng); L287→L289 (Sai); L289→L290 (Đúng); L289→L292 (Sai) | Pass |
