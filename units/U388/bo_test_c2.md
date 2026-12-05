# U388 · `TalkSlot.event` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 157–158)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U388_TalkSlot_event.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U388-WB-01 | `START → 1 → EXIT` | self.submission = Sai; self.submission = Đúng |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U388-WB-01 | P1 | Kịch bản dựng trong test: talk slot event prefers submission over schedule | assert TalkSlot.event.func(with_sub) is sub_event; assert TalkSlot.event.func(without_sub) is sched_event | self.submission = Sai; self.submission = Đúng | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`2/2`).
