# U061 · `RequestRequire.__init__` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/cfp/forms.py` (dòng 103–158)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U061_RequestRequire___init.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U061-BB-07 | Biên | min_length / max_length: P4 (biên min/max=0) | abstract min_length=0, max_length=0 | khởi tạo form | Không thêm attrs data-* và validator độ dài | Đúng như kết quả mong đợi | Pass |
| U061-BB-08 | Cận biên | min_length / max_length: P1 (cận biên min=1) | abstract min_length=1, không max, chars | khởi tạo form | attrs data-minlength=1, data-count-in='chars'; help_text chứa 'Please write at least 1 characters.' | Đúng như kết quả mong đợi | Pass |
