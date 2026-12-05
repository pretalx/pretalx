# U122 · `serialize_slot` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/orga/views/schedule.py` (dòng 243–277)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U122_serialize_slot.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U122-BB-05 | Biên | submission.duration: U3 / duration=0 (min-1) | event E (tz Europe/Berlin), schedule wip, room R1 (pk=5); ABC.duration=0, default_duration=45 | serialize_slot(slot) | Trả 45 vì 0 bị coi như chưa đặt [NGHI LỖI: dùng 'or' nên giá trị 0 hợp lệ (nếu cho phép) bị thay bằng default] | Đúng như kết quả mong đợi | Pass |
| U122-BB-06 | Cận biên | submission.duration: U2 / duration=1 (min) | event E (tz Europe/Berlin), schedule wip, room R1 (pk=5); ABC.duration=1 | serialize_slot(slot) | 'duration': 1 | Đúng như kết quả mong đợi | Pass |
