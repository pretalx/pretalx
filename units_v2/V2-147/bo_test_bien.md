# V2-147 · `GroupedSelectMultiple.optgroups` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/forms/widgets.py` (dòng 360–391)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_147_GroupedSelectMultiple_optgroups.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-147-BB-06 | Biên | `len(choices) = 0` (min, vòng lặp 0 lần) | `self.choices = []` | `optgroups("f", [])` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-07 | Cận biên | `len(choices) = 1` (min+1, vòng lặp 1 lần) | 1 lựa chọn thuộc nhóm `"G1"` | `optgroups("f", ["1"])` | Trả về 1 nhóm `("G1", [opt0], 0)` với `subindex=0`, `selected=True` | Đúng như kết quả mong đợi | Pass |
| V2-147-BB-08 | Cận biên | `len(choices) = 2` (min+2, 2 lựa chọn cùng nhóm vs khác nhóm) | 2 lựa chọn khác nhóm `"G1"` và `"G2"` | `optgroups("f", [])` | Trả về 2 nhóm với `group_index` là `0` và `1` | Đúng như kết quả mong đợi | Pass |
