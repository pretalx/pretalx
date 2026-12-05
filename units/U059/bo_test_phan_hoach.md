# U059 · `draw_dt_line` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 127–182)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U059_draw_dt_line.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| is_tick | P1: True (prefix 'HH:MM --', fill '-'); P2: False (8 space, fill ' ') | - | không có biên số – chỉ phân hoạch |
| trạng thái phòng đầu (start/end/run/none) | P1: start hoặc end; P2: run; P3: trống | - | không có biên số – chỉ phân hoạch |
| số phòng len(rooms) | P1: 1 (không có cặp); P2: >=2 | P3: 0 (IndexError rooms[0]) | 0, 1, 2, 3 |
| trạng thái phòng cuối | P1: start/end; P2: run; P3: trống | - | không có biên số – chỉ phân hoạch |
| run2 của cặp phòng | P1: run2 → lấy next(cards_by_id[pk]); P2: start2/end2 → LR*col_width; P3: trống | P4: generator card đã cạn (StopIteration) | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U059-BB-01 | is_tick: P1; trạng thái phòng đầu (start/end/run/none): P1; số phòng len(rooms): P1; trạng thái phòng cuối: P1 | dt=10:00, rooms=['A'], starting_events={A: talk}, running/ending {A: None} | is_tick=True, col_width=4 | Trả về '10:00 --' + '┌' + '────' + '┐' = '10:00 --┌────┐' | Đúng như kết quả mong đợi | Pass |
| U059-BB-02 | is_tick: P2; trạng thái phòng đầu (start/end/run/none): P2; số phòng len(rooms): P2; trạng thái phòng cuối: P2; run2 của cặp phòng: P1 | rooms=['A','B']; A run talk1(pk=1), B run talk2(pk=2); cards_by_id={1: iter(['xxxx']), 2: iter(['yyyy'])} | is_tick=False, col_width=4 | Trả về ' '*8 + '│xxxx' + '│' + 'yyyy' + '│' = '        │xxxx│yyyy│' | Đúng như kết quả mong đợi | Pass |
| U059-BB-03 | is_tick: P1; trạng thái phòng đầu (start/end/run/none): P3; số phòng len(rooms): P2; trạng thái phòng cuối: P1; run2 của cặp phòng: P2 | rooms=['A','B']; A trống; B start talk2 | is_tick=True, col_width=4 | Trả về '10:00 --' + '-----' + '┌' + '────' + '┐' | Đúng như kết quả mong đợi | Pass |
| U059-BB-04 | is_tick: P2; trạng thái phòng đầu (start/end/run/none): P1; số phòng len(rooms): P2; trạng thái phòng cuối: P3; run2 của cặp phòng: P3 | rooms=['A','B']; A end talk1 (ending_events), B trống | is_tick=False, col_width=4 | Trả về ' '*8 + '└────' + '┘' + '    ' + ' ' | Đúng như kết quả mong đợi | Pass |
| U059-BB-05 | số phòng len(rooms): P3 | rooms=[] | draw_dt_line(dt, True, {}, {}, {}, [], 4, {}) | Ném IndexError (rooms[0]) – hàm không hỗ trợ danh sách phòng rỗng | Đúng như kết quả mong đợi | Pass |
| U059-BB-06 | is_tick: P2; trạng thái phòng đầu (start/end/run/none): P3; số phòng len(rooms): P2; trạng thái phòng cuối: P2; run2 của cặp phòng: P4 | rooms=['A','B']; A trống; B run talk2 nhưng cards_by_id={2: iter([])} | is_tick=False, col_width=4 | Ném StopIteration (generator card đã cạn) | Đúng như kết quả mong đợi | Pass |
