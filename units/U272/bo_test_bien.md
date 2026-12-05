# U272 · `Command.build_room` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 134–144)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U272_Command_build_room.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U272-BB-04 | Biên | fake.random_digit() (position): min=0 | mock color_name→'Red', random_digit→0 | build_room() | Room.position==0 | Đúng như kết quả mong đợi | Pass |
| U272-BB-05 | Biên | fake.random_digit() (position): max=9 | mock color_name→'Red', random_digit→9 | build_room() | Room.position==9 | Đúng như kết quả mong đợi | Pass |
| U272-BB-06 | Cận biên | fake.random_digit() (position): min+1=1 | mock color_name→'Red', random_digit→1 | build_room() | Room.position==1 | Đúng như kết quả mong đợi | Pass |
| U272-BB-07 | Cận biên | fake.random_digit() (position): max-1=8 | mock color_name→'Red', random_digit→8 | build_room() | Room.position==8 | Đúng như kết quả mong đợi | Pass |
