# U271 · `add_attribute` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 28–33)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U271_add_attribute.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U271-WB-01 | `START → 1 → EXIT` | attrs = Sai; attrs = Đúng; attrs.get(attr, "") = Sai; attrs.get(attr, "") = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U271-WB-01 | P1 | Kịch bản dựng trong test: creates dict and handles missing none and existing | assert widgets_mod.add_attribute(None, "class", "new-cls") == {"class": "new-cls"}; assert widgets_mod.add_attribute({"class": None}, "class", "new-cls") == { "class": "new-cls" }; assert widgets_mod.add_attribute({"class": " base "}, "class", "extra") == { "class": "base extra" } | attrs = Sai; attrs = Đúng; attrs.get(attr, "") = Sai; attrs.get(attr, "") = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`4/4`).
