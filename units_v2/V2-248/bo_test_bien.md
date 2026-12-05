# V2-248 · `prompt_nonempty` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/management/commands/init.py` (dòng 29–33)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_248_prompt_nonempty.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-248-BB-05 | Biên | Số lần lặp `while` = 0; độ dài chuỗi nhập = 1 ký tự (min hợp lệ) | Giả lập `builtins.input` trả về `["a"]` | `prompt_nonempty("P: ")` | Trả về `"a"`, gọi `input` 1 lần | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-06 | Cận biên | Số lần lặp `while` = 1 (lần đầu rỗng 0 ký tự, lần 2 dài 1 ký tự) | Giả lập `builtins.input` trả về `["", "a"]` | `prompt_nonempty("P: ")` | Trả về `"a"`, gọi `input` 2 lần | Đúng như kết quả mong đợi | Pass |
| V2-248-BB-07 | Cận biên | Số lần lặp `while` = 2 (rỗng 2 lần liên tiếp rồi hợp lệ) | Giả lập `builtins.input` trả về `["", "", "a"]` | `prompt_nonempty("P: ")` | Trả về `"a"`, gọi `input` 3 lần | Đúng như kết quả mong đợi | Pass |
