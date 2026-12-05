# V2-052 · `Command.build_event` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/create_test_event.py` (dòng 54–132)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_052_Command_build_event.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-052-BB-06 | Biên | `administrators` có 0 phần tử | `admins=[]` | `end_stage="cfp", slug="s0"` | Trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-07 | Cận biên | `administrators` có 1 phần tử | `admins=[admin1]`, `track_count=2` | `end_stage="cfp", slug="s1"` | Tạo event thành công | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-08 | Biên | `random_int(min=2, max=5)` trả về 2 (min) | `admins=[admin1]`, `random_int -> 2` | `end_stage="cfp", slug="t2"` | Tạo đúng 2 `Track` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-09 | Cận biên | `random_int(min=2, max=5)` trả về 3 (min+1) | `admins=[admin1]`, `random_int -> 3` | `end_stage="cfp", slug="t3"` | Tạo đúng 3 `Track` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-10 | Cận biên | `random_int(min=2, max=5)` trả về 4 (max-1) | `admins=[admin1]`, `random_int -> 4` | `end_stage="cfp", slug="t4"` | Tạo đúng 4 `Track` | Đúng như kết quả mong đợi | Pass |
| V2-052-BB-11 | Biên | `random_int(min=2, max=5)` trả về 5 (max) | `admins=[admin1]`, `random_int -> 5` | `end_stage="cfp", slug="t5"` | Tạo đúng 5 `Track` | Đúng như kết quả mong đợi | Pass |
