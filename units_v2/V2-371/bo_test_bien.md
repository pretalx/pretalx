# V2-371 · `User.delete_files` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 262–265)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_371_User_delete_files.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.pictures.all()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.pictures.all()`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số lượng phần tử vòng lặp: 0, 1, 2 | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-371-BB-03 | Biên | số ảnh = 0 (vòng lặp 0 lần) | `super().delete_files` được stub trả về `True` | `self.pictures.all() == []` | Vòng lặp không chạy, trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-371-BB-04 | Cận biên | số ảnh = 1 (vòng lặp 1 lần) | `super().delete_files` được stub trả về `True` | `self.pictures.all() == [pic1]` | `pic1.delete()` gọi 1 lần, trả về `True` | Đúng như kết quả mong đợi | Pass |
| V2-371-BB-05 | Cận biên | số ảnh = 2 (vòng lặp nhiều lần) | `super().delete_files` được stub trả về `True` | `self.pictures.all() == [pic1, pic2]` | `pic1.delete()` và `pic2.delete()` mỗi hàm gọi 1 lần, trả về `True` | Đúng như kết quả mong đợi | Pass |
