# V2-370 · `User.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_370_User_clean.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-370-BB-05 | Biên | độ dài `self.email` = 0 (`""`) | `super().clean` và `validate_email_unique` được stub | `self.email=""`, `adding=True` | Bỏ qua chuẩn hóa, `self.email == ""`, gọi `validate_email_unique("", exclude_user=None)` | Đúng như kết quả mong đợi | Pass |
| V2-370-BB-06 | Cận biên | độ dài `self.email` = 1 (`"A"`) | `super().clean` và `validate_email_unique` được stub | `self.email="A"`, `adding=True` | Chuẩn hóa `self.email == "a"`, gọi `validate_email_unique("a", exclude_user=None)` | Đúng như kết quả mong đợi | Pass |
