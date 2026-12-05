# V2-260 · `MultiChoiceFilter.get_widget` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/filters.py` (dòng 255–266)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_260_MultiChoiceFilter_get_widget.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-260-BB-05 | Biên | `len(self.choices) = 0` (`with_counts=True`) | `self._colors() -> None` | `with_counts=True, label="Tags", choices=[]` | Trả về `SelectMultipleWithCount`, `widget.choices == []` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-06 | Cận biên | `len(self.choices) = 1`, `choice.count = 0` (biên dưới count) | `self._colors() -> None` | `with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=0)]` | `len(widget.choices) == 1`, `widget.choices[0][1].count == 0` | Đúng như kết quả mong đợi | Pass |
| V2-260-BB-07 | Cận biên | `len(self.choices) = 1`, `choice.count = 1` (cận biên dưới count) | `self._colors() -> None` | `with_counts=True, label="Tags", choices=[FilterChoice("a", "Alpha", count=1)]` | `len(widget.choices) == 1`, `widget.choices[0][1].count == 1` | Đúng như kết quả mong đợi | Pass |
