# V2-125 · `copy_slot` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/schedule/domain/slot.py` (dòng 66–75)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_125_copy_slot.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-125-BB-05 | Biên | số phần tử `slot._meta.fields`: 0 (min, vòng lặp 0 lần) | `fields=[]` | `copy_slot(slot, schedule=target, save=False)` | `new_slot.schedule is target`, không sao chép thêm thuộc tính nào | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-06 | Cận biên | số phần tử `slot._meta.fields`: 1 (min+1, vòng lặp 1 lần) | `fields=[room]` | `copy_slot(slot, schedule=target, save=False)` | Sao chép đúng 1 thuộc tính `room_id` | Đúng như kết quả mong đợi | Pass |
| V2-125-BB-07 | Cận biên | số phần tử `slot._meta.fields`: 2 (vòng lặp 2 lần: 1 bỏ qua + 1 sao chép) | `fields=[id, room]` | `copy_slot(slot, schedule=target, save=False)` | Bỏ qua `id`, sao chép `room_id` | Đúng như kết quả mong đợi | Pass |
