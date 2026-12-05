# U175 · `build_slot_vevent` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/domain/ical.py` (dòng 25–51)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U175_build_slot_vevent.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U175-WB-01 | `START → 1 → EXIT` | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Đúng; creation_time = Sai; netloc = Sai |
| P2 | U175-WB-02 | `START → 1 → EXIT` | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Đúng; creation_time = Đúng; netloc = Đúng |
| P3 | U175-WB-03 | `START → 1 → EXIT` | slot.start = Sai |
| P4 | U175-WB-04 | `START → 1 → EXIT` | slot.start = Đúng; slot.local_end = Sai |
| P5 | U175-WB-05 | `START → 1 → EXIT` | slot.start = Đúng; slot.local_end = Đúng; slot.room = Sai |
| P6 | U175-WB-06 | `START → 1 → EXIT` | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Sai |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U175-WB-01 | P1 | Kịch bản dựng trong test: uses defaults and adds event | assert len(cal.subcomponents) == 1; assert str(vevent["summary"]) == "Keynote - Ada Lovelace"; assert str(vevent["location"]) == "Main Hall"; … (+4 assert) | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Đúng; creation_time = Sai; netloc = Sai | Pass |
| U175-WB-02 | P2 | Kịch bản dựng trong test: uses explicit creation time and netloc | assert vevent["dtstamp"].dt == created; assert str(vevent["uid"]) == "pretalx-conf-XYZ@custom.example" | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Đúng; creation_time = Đúng; netloc = Đúng | Pass |
| U175-WB-03 | P3 | overrides={'start': None} | assert len(cal.subcomponents) == 0 | slot.start = Sai | Pass |
| U175-WB-04 | P4 | overrides={'local_end': None} | assert len(cal.subcomponents) == 0 | slot.start = Đúng; slot.local_end = Sai | Pass |
| U175-WB-05 | P5 | overrides={'room': None} | assert len(cal.subcomponents) == 0 | slot.start = Đúng; slot.local_end = Đúng; slot.room = Sai | Pass |
| U175-WB-06 | P6 | overrides={'submission': None} | assert len(cal.subcomponents) == 0 | slot.start = Đúng; slot.local_end = Đúng; slot.room = Đúng; slot.submission = Sai | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`12/12`).
