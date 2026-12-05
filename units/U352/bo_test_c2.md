# U352 · `BaseRichMailTextPlaceholder.explanation` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/mail/domain/placeholders.py` (dòng 196–197)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U352_BaseRichMailTextPlaceholder_explanation.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U352-WB-01 | `START → 1 → EXIT` | self._explanation = Sai |
| P2 | U352-WB-02 | `START → 1 → EXIT` | self._explanation = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U352-WB-01 | P1 | explanation=None | expected='' ¦ assert placeholder.explanation == expected | self._explanation = Sai | Pass |
| U352-WB-02 | P2 | explanation='Speaker display name' | expected='Speaker display name' ¦ assert placeholder.explanation == expected | self._explanation = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
