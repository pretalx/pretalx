# U241 · `MailContext.render_placeholder` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/context.py` (dòng 54–67)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U241_MailContext_render_placeholder.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 7`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U241-WB-01 | `START → 1 → 2 → 1 → 3 → EXIT` | L56→L57 (Đúng); L56→L58 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U241-WB-01 | P1 | Kịch bản dựng trong test: mail context render placeholder caches value | assert first == "hi Ada"; assert second == "hi Ada"; assert calls == [{"name": "Ada"}] | L56→L57 (Đúng); L56→L58 (Sai) | Pass |
