# U328 · `SessionValidityMiddleware.__call__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/middleware/security.py` (dòng 64–65)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U328_SessionValidityMiddleware___call.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U328-WB-01 | `START → 1 → EXIT` | self._gate(request) = Sai; self._gate(request) = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U328-WB-01 | P1 | Kịch bản dựng trong test: session validity middleware call branches | assert mw(request) is gate_resp; assert mw(request) is downstream | self._gate(request) = Sai; self._gate(request) = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
