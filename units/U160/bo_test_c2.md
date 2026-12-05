# U160 · `Button.__init__` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/ui.py` (dòng 23–55)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U160_Button___init.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U160-WB-01 | `START → 1 → EXIT` | label = Sai; label = Đúng; color = Sai; color = Đúng; size = Sai; size = Đúng; icon = Sai; icon = Đúng; icon is not None = Sai; _type = Sai; _type = Đúng |
| P2 | U160-WB-02 | `START → 1 → EXIT` | label = Sai; color = Sai; size = Sai; icon = Sai; icon is not None = Đúng; _type = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U160-WB-01 | P1 | Kịch bản dựng trong test: with custom arguments and none icon | assert custom.label == "Publish"; assert custom.color == "primary"; assert custom.size == "lg"; … (+7 assert) | label = Sai; label = Đúng; color = Sai; color = Đúng; size = Sai; size = Đúng; icon = Sai; icon = Đúng; icon is not None = Sai; _type = Sai; _type = Đúng | Pass |
| U160-WB-02 | P2 | Kịch bản dựng trong test: uses defaults | assert button.label == Button.label; assert button.color == "success"; assert button.size == ""; … (+7 assert) | label = Sai; color = Sai; size = Sai; icon = Sai; icon is not None = Đúng; _type = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`12/12`).
