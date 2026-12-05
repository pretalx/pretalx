# U020 · `draw_grid_for_day` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 185–234)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U020_draw_grid_for_day.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| số talk trong day['rooms'] | P1: >=1 talk | P2: 0 talk → None | 0, 1, 2 |
| day['first_start']/['last_end'] | P1: có khóa → dùng giá trị; P2: không có → min(start)/max(local_end) | - | không có biên số – chỉ phân hoạch |
| room dict có khóa 'talks' | P1: có | P2: thiếu khóa 'talks' (dòng talks_by_room dùng r['talks']) | không có biên số – chỉ phân hoạch |
| tên phòng sau strip_control_characters | P1: duy nhất | P2: trùng tên → gộp/ghi đè | không có biên số – chỉ phân hoạch |
| khoảng thời gian global_end-global_start (bước 5 phút) | P1: >=0 | - | 0 phút (1 dòng thời gian), 5 phút, 60 phút |
| phút của mốc (tick 00/30) | P1: phút 0/30 → is_tick True; P2: khác → False | - | hh:25, hh:30, hh:35 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U020-BB-01 | số talk trong day['rooms']: P1; day['first_start']/['last_end']: P2; room dict có khóa 'talks': P1; tên phòng sau strip_control_characters: P1; khoảng thời gian global_end-global_start (bước 5 phút): P1; phút của mốc (tick 00/30): P1 | day={'rooms':[{'name':'A','talks':[t1 10:00-10:30]}]}, không có khóa first_start/last_end | draw_grid_for_day(day), col_width=20 | Chuỗi: dòng 1 = '        ¦ ' + 'A'.ljust(18); tiếp theo 7 dòng thời gian (10:00→10:30 bước 5'); dòng 10:00 bắt đầu '10:00 --' (tick) | Đúng như kết quả mong đợi | Pass |
| U020-BB-02 | số talk trong day['rooms']: P1; day['first_start']/['last_end']: P1; room dict có khóa 'talks': P1; tên phòng sau strip_control_characters: P1; khoảng thời gian global_end-global_start (bước 5 phút): P1; phút của mốc (tick 00/30): P2 | day có 'first_start'=09:00, 'last_end'=11:00; phòng A 1 talk 10:00-10:30 | draw_grid_for_day(day), col_width=20 | Lưới có 1 dòng header + 25 dòng (09:00→11:00 bước 5'); dòng 09:05 (không tick) bắt đầu bằng 8 dấu cách | Đúng như kết quả mong đợi | Pass |
| U020-BB-03 | số talk trong day['rooms']: P2 | day={'rooms':[{'name':'A','talks':[]}]} | draw_grid_for_day(day) | Trả về None | Đúng như kết quả mong đợi | Pass |
| U020-BB-04 | số talk trong day['rooms']: P1; room dict có khóa 'talks': P2 | rooms=[{'name':'A','talks':[t1]}, {'name':'B'}] | draw_grid_for_day(day) | Mong đợi phòng B coi như không có talk [NGHI LỖI: KeyError 'talks' vì dòng talks_by_room dùng r['talks'] trong khi talk_list dùng room.get('talks', [])] | XFAIL (NGHI LỖI: KeyError 'talks' vì dòng talks_by_room dùng r['talks'] trong khi talk_list dùng room.get('talks', [])) | XFAIL |
| U020-BB-05 | số talk trong day['rooms']: P1; tên phòng sau strip_control_characters: P2 | 2 phòng cùng tên 'Hall' (khác nhau ký tự điều khiển), mỗi phòng 1 talk | draw_grid_for_day(day) | Mong đợi cả 2 talk được vẽ [NGHI LỖI: talks_by_room ghi đè theo tên, talk của phòng đầu bị mất khỏi lưới] | XFAIL (NGHI LỖI: talks_by_room ghi đè theo tên, talk của phòng đầu bị mất khỏi lưới) | XFAIL |
