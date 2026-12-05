# U334 · `TableSerializer.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/tables/export.py` (dòng 47–49)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U334_TableSerializer___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U334-WB-01 | `START → 1 → EXIT` | options = Sai; options = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U334-WB-01 | P1 | Kịch bản dựng trong test: table serializer init merges defaults and options | assert default_ser.event is event; assert default_ser.options["delimiter"] == ","; assert custom_ser.options["delimiter"] == ";" | options = Sai; options = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
