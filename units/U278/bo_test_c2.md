# U278 · `ActionConfirmMixin.action_back_url` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 435–441)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U278_ActionConfirmMixin_action_back_url.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 7`, `E = 8`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U278-WB-01 | `START → 1 → 2 → 1 → 3 → 4 → 3 → 5 → EXIT` | L436→L437 (Đúng); L436→L438 (Sai); L438→L439 (Đúng); L438→L441 (Sai) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U278-WB-01 | P1 | Kịch bản dựng trong test: action confirm mixin action back url branches | assert view.action_back_url == "/custom-next/"; assert view.action_back_url == "/from-back/"; assert view.action_back_url == "/events/1" | L436→L437 (Đúng); L436→L438 (Sai); L438→L439 (Đúng); L438→L441 (Sai) | Pass |
