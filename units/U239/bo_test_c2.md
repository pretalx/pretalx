# U239 · `GenericVerifyView.render_result` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/verification.py` (dòng 131–138)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U239_GenericVerifyView_render_result.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 5`, `V(G) = 2`, `C2 = 2/2 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U239-WB-01 | `START → 1 → 3 → EXIT` | L133→L135 (Sai) |
| P2 | U239-WB-02 | `START → 1 → 2 → EXIT` | L133→L134 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U239-WB-01 | P1 | user=None; kind='verify'; error='invalid' | expected_target_email=None ¦ assert context["error"] == error; assert context["kind"] == kind; assert context["target_email"] == expected_target_email; … (+2 assert) | L133→L135 (Sai) | Pass |
| U239-WB-02 | P2 | user=namespace(email='old@example.com', pending_email='new@example.com'); kind='change'; error=None | expected_target_email='new@example.com' ¦ assert context["error"] == error; assert context["kind"] == kind; assert context["target_email"] == expected_target_email; … (+2 assert) | L133→L134 (Đúng) | Pass |
