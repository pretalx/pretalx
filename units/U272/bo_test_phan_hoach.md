# U272 · `Command.build_room` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 134–144)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U272_Command_build_room.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| fake.color_name() | P1: CamelCase nhiều từ → tách bằng khoảng trắng; P2: một từ | P3: toàn chữ thường (không khớp regex) → giữ nguyên | không có biên số – chỉ phân hoạch |
| fake.random_digit() (position) | P1: 0..9 | - | min=0, min+1=1, max-1=8, max=9 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U272-BB-01 | fake.color_name(): P1; fake.random_digit() (position): P1 | self.event tồn tại; mock color_name→'DarkSlateGray', random_digit→5 | build_room() | Tạo Room event=self.event, name='Dark Slate Gray Room', position=5 | Đúng như kết quả mong đợi | Pass |
| U272-BB-02 | fake.color_name(): P2; fake.random_digit() (position): P1 | mock color_name→'Red', random_digit→3 | build_room() | Room name='Red Room', position=3 | Đúng như kết quả mong đợi | Pass |
| U272-BB-03 | fake.color_name(): P3 | mock color_name→'gray', random_digit→5 | build_room() | Room name='gray Room' | Đúng như kết quả mong đợi | Pass |
