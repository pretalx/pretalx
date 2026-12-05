# U294 · `RoomHide.perform_action` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 550–558)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U294_RoomHide_perform_action.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 4`, `E = 3`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U294-WB-01 | `START → 1 → EXIT` | except ValidationError = khớp |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U294-WB-01 | P1 | Kịch bản dựng trong test: room hide perform action validation error | assert error_calls == [(view.request, schedule_views.ROOM_IN_USE_ERROR)] | except ValidationError = khớp | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`1/2`).
