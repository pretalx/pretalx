# U321 · `TeamViewSet.invite` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/api/views/team.py` (dòng 107–121)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U321_TeamViewSet_invite.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U321-WB-01 | `START → 1 → EXIT` | except DjangoValidationError = khớp |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U321-WB-01 | P1 | Kịch bản dựng trong test: team invite translates django validation error | assert exc_info.value.detail == ["Already invited"]; ném exceptions.ValidationError | except DjangoValidationError = khớp | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`1/2`).
