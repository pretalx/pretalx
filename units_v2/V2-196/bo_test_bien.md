# V2-196 · `SubmissionInfoForm.save` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/forms/submission.py` (dòng 198–206)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_196_SubmissionInfoForm_save.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-196-BB-05 | Biên | `len(self.default_values) == 0` (vòng lặp 0 lần) | stub `super().save`, `self.default_values={}`, `self.cleaned_data={}` | `form.save()` | Không gán thuộc tính nào lên `instance`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-06 | Cận biên | `len(self.default_values) == 1` (vòng lặp 1 lần) | stub `super().save`, `self.default_values={"a": 1}`, `self.cleaned_data={}` | `form.save()` | Gán `instance.a = 1`, trả về `result` | Đúng như kết quả mong đợi | Pass |
| V2-196-BB-07 | Cận biên | `len(self.default_values) == 2` (vòng lặp 2 lần) | stub `super().save`, `self.default_values={"a": 1, "b": 2}`, `self.cleaned_data={}` | `form.save()` | Gán cả `instance.a = 1` và `instance.b = 2`, trả về `result` | Đúng như kết quả mong đợi | Pass |
