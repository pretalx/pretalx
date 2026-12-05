# U217 · `ScheduleAvailabilities.get` — Bộ test Hộp trắng (C2)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 358–371)
- Test File: `kiemthu_tests/Unit/bo_test_c2/test_U217_ScheduleAvailabilities_get.py`
- CFG: [cfg.txt](./cfg.txt) (`N = 3`, `E = 2`, `V(G) = 1`, `C2 = 0/0 (N/A)`)

## 1. Test Paths (theo số node trong `cfg.txt`)

| Path | Test Case ID | Đường đi (theo số node CFG) | Các nhánh / điều kiện phủ |
|---|---|---|---|
| P1 | U217-WB-01 | `START → 1 → EXIT` | for av in room.full_availability = lặp; for av in room.full_availability = thoát; for room in request.event.rooms.visible().prefetc… = lặp; for room in request.event.rooms.visible().prefetc… = thoát; for av in avails = lặp; for av in avails = thoát; for talk_id, avails in merged_speaker_availabilit… = lặp; for talk_id, avails in merged_speaker_availabilit… = thoát |

## 2. Bảng Test Case Hộp trắng (C2)

| Test Case ID | Path | Input | Expected Output (EO) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| U217-WB-01 | P1 | Kịch bản dựng trong test: schedule availabilities get serializes rooms and talks | assert response.status_code == 200; assert rooms_query.prefetch_args == ("availabilities",); assert json.loads(response.content) == { "talks": {"101": [{"full": False, "t": 2}]}, "rooms": {"4": [{"full": False, "r": 1}]}, } | for av in room.full_availability = lặp; for av in room.full_availability = thoát; for room in request.event.rooms.visible().prefetc… = lặp; for room in request.event.rooms.visible().prefetc… = thoát; for av in avails = lặp; for av in avails = thoát; for talk_id, avails in merged_speaker_availabilit… = lặp; for talk_id, avails in merged_speaker_availabilit… = thoát | Pass |

## 3. Ghi chú về unit `C2 = N/A`

- Công cụ `coverage.py` không ghi nhận nhánh giữa các dòng; kiểm chứng bằng bảng điều kiện con (`8/8`).
