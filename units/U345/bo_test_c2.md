# U345 · `CRUDView.get_back_button` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/common/views/generic.py` (dòng 540–541)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U345_CRUDView_get_back_button.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U345-WB-01 | `START → 1 → EXIT` | self.next_url = Đúng |
| P2 | U345-WB-02 | `START → 1 → EXIT` | self.next_url = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U345-WB-01 | P1 | next_url='/back-here/' | expected_url='/back-here/' ¦ assert view.get_back_button() == f"btn:{expected_url}" | self.next_url = Đúng | Pass |
| U345-WB-02 | P2 | next_url=None | expected_url='/list-url/' ¦ assert view.get_back_button() == f"btn:{expected_url}" | self.next_url = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
