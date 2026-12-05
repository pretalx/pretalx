# U202 · `ProfileStep.set_data` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/cfp/flow/steps.py` (dòng 427–438)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U202_ProfileStep_set_data.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 5`, `E = 6`, `V(G) = 3`, `C2 = 4/4 (100.0%)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U202-WB-01 | `START → 1 → 2 → EXIT` | L433→L434 (Đúng); L435→thoát hàm (Sai) |
| P2 | U202-WB-02 | `START → 1 → EXIT` | L433→thoát hàm (Sai) |
| P3 | U202-WB-03 | `START → 1 → 2 → 3 → EXIT` | L433→L434 (Đúng); L435→L436 (Đúng) |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U202-WB-01 | P1 | request_obj=<WSGIRequest: POST '/profile/'> | expected_action=None ¦ assert "avatar_action" not in profile_data; assert profile_data["avatar_action"] == expected_action | L433→L434 (Đúng); L435→thoát hàm (Sai) | Pass |
| U202-WB-02 | P2 | request_obj=None | expected_action=None ¦ assert "avatar_action" not in profile_data; assert profile_data["avatar_action"] == expected_action | L433→thoát hàm (Sai) | Pass |
| U202-WB-03 | P3 | request_obj=<WSGIRequest: POST '/profile/'> | expected_action='upload' ¦ assert "avatar_action" not in profile_data; assert profile_data["avatar_action"] == expected_action | L433→L434 (Đúng); L435→L436 (Đúng) | Pass |
