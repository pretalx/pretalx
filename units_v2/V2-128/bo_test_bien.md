# V2-128 · `draw_schedule_list` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 14–38)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_128_draw_schedule_list.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-128-BB-07 | Biên | `len(data) == 0` (biên dưới vòng lặp ngày) | Danh sách ngày rỗng | `draw_schedule_list([])` | `""` | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-08 | Cận biên | `len(data) == 1` (1 ngày có 1 talk) | 1 ngày với 1 talk hợp lệ | `draw_schedule_list([day1])` | Chuỗi có đúng 1 tiêu đề ngày và 1 dòng talk | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-09 | Cận biên | `len(data) == 2` (2 ngày liên tiếp đều có talk) | 2 ngày 2025-05-01 và 2025-05-02, mỗi ngày 1 talk | `draw_schedule_list([day1, day2])` | Chuỗi có đủ 2 tiêu đề ngày và 2 dòng talk theo thứ tự ngày | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-10 | Biên | `len(talks) == 0` trong 1 ngày | 1 ngày có `rooms=[{"talks": []}]` | `draw_schedule_list([empty_day])` | `""` (bỏ qua ngày không có talk) | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-11 | Cận biên | `len(talks) == 1` trong 1 ngày | 1 ngày có đúng 1 talk | `draw_schedule_list([one_talk_day])` | In tiêu đề ngày và đúng 1 dòng talk | Đúng như kết quả mong đợi | Pass |
| V2-128-BB-12 | Cận biên | `len(talks) == 2` trong 1 ngày | 1 ngày có 2 talk (15:00 và 09:00) | `draw_schedule_list([two_talk_day])` | In tiêu đề ngày và 2 dòng talk đã sắp xếp (09:00 trước 15:00) | Đúng như kết quả mong đợi | Pass |
