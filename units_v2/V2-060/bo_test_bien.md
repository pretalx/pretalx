# V2-060 · `FormSignalMixin.extra_forms` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/generic.py` (dòng 76–92)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_060_FormSignalMixin_extra_forms.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-060-BB-06 | Biên | `send_robust` trả về 0 phần tử (`[]`) | `responses=[]` | `view.extra_forms` | Trả về `[]` (vòng lặp 0 lần) | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-07 | Cận biên | `send_robust` trả về 1 phần tử | `responses=[(r1, "f1")]` | `view.extra_forms` | Trả về `["f1"]` (vòng lặp 1 lần) | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-08 | Cận biên | `send_robust` trả về 2 phần tử | `responses=[(r1, "f1"), (r2, "f2")]` | `view.extra_forms` | Trả về `["f1", "f2"]` (vòng lặp 2 lần) | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-09 | Biên | `response` là `list` độ dài 0 (`[]`) | `responses=[(r1, [])]` | `view.extra_forms` | Trả về `[]` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-10 | Cận biên | `response` là `list` độ dài 1 (`["f1"]`) | `responses=[(r1, ["f1"])]` | `view.extra_forms` | Trả về `["f1"]` | Đúng như kết quả mong đợi | Pass |
| V2-060-BB-11 | Cận biên | `response` là `list` độ dài 2 (`["f1", "f2"]`) | `responses=[(r1, ["f1", "f2"])]` | `view.extra_forms` | Trả về `["f1", "f2"]` | Đúng như kết quả mong đợi | Pass |
