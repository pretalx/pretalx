# V2-249 · `Command.handle` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/sendtestemail.py` (dòng 21–36)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_249_Command_handle.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-249-BB-06 | Biên | `len(options["email"]) = 0` (vòng lặp 0 lần, min) | Stub `self` và `task_send_transient.apply` | `handle(email=[])` | 0 lần gọi `apply`, 0 dòng ghi ra `stdout` | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-07 | Cận biên | `len(options["email"]) = 1` (vòng lặp 1 lần, min+1) | Stub `self` và `task_send_transient.apply` | `handle(email=["u1@example.com"])` | 1 lần gọi `apply`, 1 dòng ghi ra `stdout` | Đúng như kết quả mong đợi | Pass |
| V2-249-BB-08 | Cận biên | `len(options["email"]) = 2` (vòng lặp 2 lần) | Stub `self` và `task_send_transient.apply` | `handle(email=["u1@example.com", "u2@example.com"])` | 2 lần gọi `apply`, 2 dòng ghi ra `stdout` theo đúng thứ tự | Đúng như kết quả mong đợi | Pass |
