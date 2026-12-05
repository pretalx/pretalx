# V2-078 · `markdown_engine` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/templatetags/rich_text.py` (dòng 278–339)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_078_markdown_engine.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-078-BB-07 | Biên | `len(lines)` = 0 (min, P1) | Preprocessor `breakless_lists` | `pp.run([])` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-08 | Cận biên | `len(lines)` = 1 (min+1, 1 mục list) | Preprocessor `breakless_lists` | `pp.run(["- a"])` | `["", "- a"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-09 | Cận biên | `len(lines)` = 2 (2 mục list liên tiếp) | Preprocessor `breakless_lists` | `pp.run(["- a", "- b"])` | `["", "- a", "- b"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-10 | Biên | Thụt lề 0 khoảng trắng (`^ {0,3}`, min khớp) | Preprocessor `breakless_lists` | `pp.run(["Intro", "- a"])` | `["Intro", "", "- a"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-11 | Biên | Thụt lề 3 khoảng trắng (`^ {0,3}`, max khớp) | Preprocessor `breakless_lists` | `pp.run(["Intro", "   - a"])` | `["Intro", "", "   - a"]` | Đúng như kết quả mong đợi | Pass |
| V2-078-BB-12 | Cận biên | Thụt lề 4 khoảng trắng (`max+1`, không khớp `LIST_INTERRUPT_RE`) | Preprocessor `breakless_lists` | `pp.run(["Intro", "    - a"])` | `["Intro", "    - a"]` | Đúng như kết quả mong đợi | Pass |
