# V2-048 · `find_slots` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/components.py` (dòng 79–88)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_048_find_slots.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-048-BB-06 | Biên | `nodelist` độ dài 0 (`[]`) | — | `nodelist=[]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-07 | Cận biên | `nodelist` độ dài 1 | `s1` là `SlotNode` | `nodelist=[s1]` | `[s1]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-08 | Cận biên | `nodelist` độ dài 2 | `s1, s2` là `SlotNode` | `nodelist=[s1, s2]` | `[s1, s2]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-09 | Biên | `node.child_nodelists` độ dài 0 (`()`) | `node` thường có `child_nodelists=()` | `nodelist=[node]` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-10 | Cận biên | `node.child_nodelists` độ dài 1 | `node` thường có `child_nodelists=("a",)`, `a=[s1]` | `nodelist=[node]` | `[s1]` | Đúng như kết quả mong đợi | Pass |
| V2-048-BB-11 | Cận biên | `node.child_nodelists` độ dài 2 | `node` thường có `child_nodelists=("a", "b")`, `a=[s1]`, `b=[s2]` | `nodelist=[node]` | `[s1, s2]` | Đúng như kết quả mong đợi | Pass |
