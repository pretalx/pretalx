# V2-371 · `User.delete_files` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_371_User_delete_files.py`

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-371-BB-03 | Biên | số ảnh = 0 (vòng lặp 0 lần) | `super().delete_files` được stub trả về `True` | `self.pictures.all() == []` | Vòng lặp không chạy, trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-371-BB-04 | Cận biên | số ảnh = 1 (vòng lặp 1 lần) | `super().delete_files` được stub trả về `True` | `self.pictures.all() == [pic1]` | `pic1.delete()` gọi 1 lần, trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-371-BB-05 | Cận biên | số ảnh = 2 (vòng lặp nhiều lần) | `super().delete_files` được stub trả về `True` | `self.pictures.all() == [pic1, pic2]` | `pic1.delete()` và `pic2.delete()` mỗi hàm gọi 1 lần, trả về `True` | Đúng như kết quả mong đợi | Pass |
