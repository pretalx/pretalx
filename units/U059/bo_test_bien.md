# U059 · `draw_dt_line` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 127–182)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U059_draw_dt_line.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U059-BB-07 | Biên | số phòng len(rooms): P1 (biên số phòng=1) | dt=10:00, rooms=['A'], mọi dict {A: None} | is_tick=False, col_width=4 | Trả về ' '*8 + ' '*5 + ' ' (14 dấu cách) | Đúng như kết quả mong đợi | Pass |
| U059-BB-08 | Cận biên | số phòng len(rooms): P3 (cận biên số phòng=0) | rooms=[] | draw_dt_line(dt, False, {}, {}, {}, [], 4, {}) | Ném IndexError (rooms[0]) | Đúng như kết quả mong đợi | Pass |
| U059-BB-09 | Cận biên | số phòng len(rooms): P2 (cận biên số phòng=2) | rooms=['A','B'], A run talk1, B trống; cards_by_id={1: iter(['xxxx'])} | is_tick=False, col_width=4 | Trả về '        │xxxx│    ' + ' ' (get_line_parts trả '│', phòng B fill 4 space, phòng cuối trống thêm ' ') | Đúng như kết quả mong đợi | Pass |
