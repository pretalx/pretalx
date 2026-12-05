# U343 · `CreateOrUpdateView.get_log_action` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 190–191)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U343_CreateOrUpdateView_get_log_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U343-WB-01 | `START → 1 → EXIT` | self.permission_action == "create" = Đúng |
| P2 | U343-WB-02 | `START → 1 → EXIT` | self.permission_action == "create" = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U343-WB-01 | P1 | permission_action='create' | expected='.create' ¦ assert view.get_log_action() == expected | self.permission_action == "create" = Đúng | Pass |
| U343-WB-02 | P2 | permission_action='update' | expected='.update' ¦ assert view.get_log_action() == expected | self.permission_action == "create" = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
