# U267 · `check_pillow_webp` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/checks.py` (dòng 247–266)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U267_check_pillow_webp.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U267-WB-01 | `START → 2 → 4 → EXIT` | L252→L266 (Sai) |
| P2 | U267-WB-02 | `START → 2 → 3 → EXIT` | L252→L253 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U267-WB-01 | P1 | Kịch bản dựng trong test: ok when webp supported | assert checks.check_pillow_webp(app_configs=None) == [] | L252→L266 (Sai) | Pass |
| U267-WB-02 | P2 | Kịch bản dựng trong test: warns when webp unsupported | assert len(messages) == 1; assert messages[0].level == WARNING; assert messages[0].id == "pretalx.W005" | L252→L253 (Đúng) | Pass |
