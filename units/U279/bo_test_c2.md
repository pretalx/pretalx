# U279 · `ActionConfirmMixin.get_context_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/mixins.py` (dòng 449–458)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U279_ActionConfirmMixin_get_context_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 6`, `E = 6`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U279-WB-01 | `START → 2 → 3 → 2 → 4 → EXIT` | L451→L452 (lặp); L451→L454 (thoát vòng lặp) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U279-WB-01 | P1 | Kịch bản dựng trong test: action confirm mixin get context data handles callable and static values | assert ctx["extra"] == "val"; assert ctx["action_text"] == "Dynamic warning"; assert ctx["action_title"] == "Static title"; … (+3 assert) | L451→L452 (lặp); L451→L454 (thoát vòng lặp) | Pass |
