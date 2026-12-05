# U312 · `draw_ascii_schedule` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/agenda/views/ascii.py` (dòng 249–252)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U312_draw_ascii_schedule.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| output_format | P1: 'list'; P2: 'table' (mặc định) / giá trị khác | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U312-BB-01 | output_format: P1 | data = 1 ngày có 1 talk 10:00 'Talk' (Alice, en) phòng 'A' | output_format='list' | Trả về kết quả draw_schedule_list(data): chứa '* \033[33m10:00\033[0m Talk, Alice (en); in A' | Đúng như kết quả mong đợi | Pass |
| U312-BB-02 | output_format: P2 | như trên | không truyền output_format (mặc định 'table') | Trả về draw_schedule_grid(data, col_width=20): chứa header '        ¦ A...' | Đúng như kết quả mong đợi | Pass |
| U312-BB-03 | output_format: P2 | như trên | output_format='xyz' | Rơi về dạng lưới giống 'table' | Đúng như kết quả mong đợi | Pass |
