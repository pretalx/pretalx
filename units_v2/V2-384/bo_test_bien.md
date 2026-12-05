# V2-384 · `ReviewScoreCategoryForm.get_label_fields` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/review.py` (dòng 181–184)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_384_ReviewScoreCategoryForm_get_label_fields.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-384-BB-04 | Biên | `len(self.label_fields) = 0` (biên dưới vòng lặp) | `fields = {}` | `self.label_fields = []` | `[]` | Đúng như kết quả mong đợi | Pass |
| V2-384-BB-05 | Cận biên | `len(self.label_fields) = 1` (min + 1) | `fields = {"value_1": "v1", "label_1": "l1"}` | `self.label_fields = [{"score": obj(id=1)}]` | `[("v1", "l1")]` | Đúng như kết quả mong đợi | Pass |
| V2-384-BB-06 | Cận biên | `len(self.label_fields) = 2` (min + 2) | `fields` có đủ cặp cho `id=1` và `id=2` | `self.label_fields` gồm 2 phần tử `id=1`, `id=2` | `[("v1", "l1"), ("v2", "l2")]` | Đúng như kết quả mong đợi | Pass |
