# U368 · `RecoverView.dispatch` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/auth.py` (dòng 126–131)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U368_RecoverView_dispatch.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U368-WB-01 | `START → 1 → EXIT` | except User.DoesNotExist = khớp |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U368-WB-01 | P1 | Kịch bản dựng trong test: recover view dispatch handles missing user | assert result == "invalid-token-response"; assert view.user is None | except User.DoesNotExist = khớp | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`1/2`).
