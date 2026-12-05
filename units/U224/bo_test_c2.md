# U224 · `is_agenda_visible` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/agenda/rules.py` (dòng 39–46)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U224_is_agenda_visible.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U224-WB-01 | `START → 1 → EXIT` | event = Đúng; event.is_public = Đúng; event.get_feature_flag("show_schedule") = Sai |
| P2 | U224-WB-02 | `START → 1 → EXIT` | event = Đúng; event.is_public = Sai |
| P3 | U224-WB-03 | `START → 1 → EXIT` | event = Đúng; event.is_public = Đúng; event.get_feature_flag("show_schedule") = Đúng |
| P4 | U224-WB-04 | `START → 1 → EXIT` | event = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U224-WB-01 | P1 | is_public=True; show_schedule=False; has_schedule=True | expected=False ¦ assert is_agenda_visible(None, event) is expected | event = Đúng; event.is_public = Đúng; event.get_feature_flag("show_schedule") = Sai | Pass |
| U224-WB-02 | P2 | is_public=False; show_schedule=True; has_schedule=True | expected=False ¦ assert is_agenda_visible(None, event) is expected | event = Đúng; event.is_public = Sai | Pass |
| U224-WB-03 | P3 | is_public=True; show_schedule=True; has_schedule=False | expected=False ¦ assert is_agenda_visible(None, event) is expected | event = Đúng; event.is_public = Đúng; event.get_feature_flag("show_schedule") = Đúng | Pass |
| U224-WB-04 | P4 | Kịch bản dựng trong test: when wrapped object has no event | assert is_agenda_visible(None, ObjectWithoutEvent()) is False | event = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`6/6`).
