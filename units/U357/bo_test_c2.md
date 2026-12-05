# U357 · `ReviewAssignImportForm.clean_import_file` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/forms/review.py` (dòng 243–249)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U357_ReviewAssignImportForm_clean_import_file.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U357-WB-01 | `START → 1 → EXIT` | except (ValueError, UnicodeDecodeError) = khớp |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U357-WB-01 | P1 | bad_file=<_io.StringIO object at 0x00000229EB05F1C0> | ném forms.ValidationError | except (ValueError, UnicodeDecodeError) = khớp | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`1/2`).
