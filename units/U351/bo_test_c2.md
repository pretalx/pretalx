# U351 · `TrustedPlainMailTextPlaceholder.render` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 165–166)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U351_TrustedPlainMailTextPlaceholder_render.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U351-WB-01 | `START → 1 → EXIT` | for key in self._args = lặp; for key in self._args = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U351-WB-01 | P1 | Kịch bản dựng trong test: trusted plain mail text placeholder render | assert result == "Ada @ Conf" | for key in self._args = lặp; for key in self._args = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
