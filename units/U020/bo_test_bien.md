# U020 · `draw_grid_for_day` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 185–234)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U020_draw_grid_for_day.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U020-BB-06 | Biên | số talk trong day['rooms']: P2 (biên số talk=0) | day={'rooms':[{'name':'A','talks':[]}]} | draw_grid_for_day(day) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U020-BB-07 | Biên | khoảng thời gian global_end-global_start (bước 5 phút): P1 (biên khoảng thời gian=0 phút) | first_start=last_end=10:00, 1 talk 10:00-10:00 | col_width=20 | Header + 1 dòng thời gian bắt đầu '10:00 --' | Đúng như kết quả mong đợi | Pass |
| U020-BB-08 | Cận biên | số talk trong day['rooms']: P1; day['first_start']/['last_end']: P2 (cận biên số talk=1) | 1 phòng 'A', 1 talk 10:00-10:30 (duration 30) | col_width=20 | Chuỗi: dòng 1 = '        ¦ ' + 'A'.ljust(18); tiếp theo 7 dòng (10:00→10:30 bước 5'); dòng 10:00 và 10:30 có tiền tố '10:00 --'/'10:30 --', các dòng giữa bắt đầu 8 dấu cách | Đúng như kết quả mong đợi | Pass |
| U020-BB-09 | Cận biên | số talk trong day['rooms']: P1 (cận biên số talk=2) | phòng A talk 10:00-10:30, phòng B talk 10:15-10:45 | col_width=20 | Header có 2 cột 'A', 'B' cách nhau ' ¦ '; số dòng thời gian = 10 (10:00→10:45) | Đúng như kết quả mong đợi | Pass |
| U020-BB-10 | Cận biên | khoảng thời gian global_end-global_start (bước 5 phút): P1 (cận biên khoảng thời gian=5 phút) | 1 talk 10:00-10:05, không có first_start/last_end | col_width=20 | Header + 2 dòng thời gian: dòng 10:00 bắt đầu '10:00 --' (tick), dòng 10:05 bắt đầu 8 dấu cách | Đúng như kết quả mong đợi | Pass |
