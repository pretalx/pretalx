# V2-191 · `TalkSlot.id_suffix` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/models/slot.py` (dòng 220–230)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_191_TalkSlot_id_suffix.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-191-BB-06 | Cận biên | `len(all_slots) == 0` (`1 - 1`, P3) | Cờ `present_multiple_times` bật; `all_slots = []` | `TalkSlot.id_suffix.func(slot)` | Ném `ValueError` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-07 | Biên | `len(all_slots) == 1` (ngưỡng `== 1`, P1) | Cờ `present_multiple_times` bật; `all_slots = [slot]` | `TalkSlot.id_suffix.func(slot)` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-08 | Cận biên | `len(all_slots) == 2` (`1 + 1`, P2, vị trí đầu) | Cờ `present_multiple_times` bật; `all_slots = [slot, other]` | `TalkSlot.id_suffix.func(slot)` | `"-0"` | Đúng như kết quả mong đợi | Pass |
| V2-191-BB-09 | Cận biên | `len(all_slots) == 2` (`1 + 1`, P2, vị trí cuối) | Cờ `present_multiple_times` bật; `all_slots = [other, slot]` | `TalkSlot.id_suffix.func(slot)` | `"-1"` | Đúng như kết quả mong đợi | Pass |
