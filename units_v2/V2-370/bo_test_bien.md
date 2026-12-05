# V2-370 · `User.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/person/models/user.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_370_User_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.email``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``self._state.adding``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.email`` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | độ dài `self.email`: 0 (`""`) vs 1 (`"A"`) | Xét biên mạnh (OFAT) |
| ``self._state.adding`` | bool | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-370-BB-05 | Biên | độ dài `self.email` = 0 (`""`) | `super().clean` và `validate_email_unique` được stub | `self.email=""`, `adding=True` | Bỏ qua chuẩn hóa, `self.email == ""`, gọi `validate_email_unique("", exclude_user=None)` | Đúng như kết quả mong đợi | Pass |
| V2-370-BB-06 | Cận biên | độ dài `self.email` = 1 (`"A"`) | `super().clean` và `validate_email_unique` được stub | `self.email="A"`, `adding=True` | Chuẩn hóa `self.email == "a"`, gọi `validate_email_unique("a", exclude_user=None)` | Đúng như kết quả mong đợi | Pass |
