# V2-370 · `User.clean` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/models/user.py` (dòng 171–177)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_370_User_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.email``, ``self._state.adding``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.email``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.email` | P1: chuỗi không rỗng (độ dài ≥ 1, có chữ hoa/khoảng trắng) → chuẩn hóa `lower().strip()`; P2: chuỗi rỗng `""` hoặc `None` → giữ nguyên | — | độ dài `self.email`: 0 (`""`) vs 1 (`"A"`) |
| `self._state.adding` | P1: `True` → `exclude_user=None`; P2: `False` → `exclude_user=self` | — (kiểu bool) | `bool` không có biên |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-370-BB-01 | self.email: P1; _state.adding: P1 | `super().clean` và `validate_email_unique` được stub | `self.email="  Alice@Example.COM  "`, `adding=True` | `self.email == "alice@example.com"`; `super().clean()` được gọi; `validate_email_unique("alice@example.com", exclude_user=None)` | Đúng như kết quả mong đợi | Pass |
| V2-370-BB-02 | self.email: P1; _state.adding: P2 | `super().clean` và `validate_email_unique` được stub | `self.email="Bob@Test.Org"`, `adding=False` | `self.email == "bob@test.org"`; `validate_email_unique("bob@test.org", exclude_user=user)` | Đúng như kết quả mong đợi | Pass |
| V2-370-BB-03 | self.email: P2 (`""`); _state.adding: P1 | `super().clean` và `validate_email_unique` được stub | `self.email=""`, `adding=True` | `self.email == ""`; `validate_email_unique("", exclude_user=None)` | Đúng như kết quả mong đợi | Pass |
| V2-370-BB-04 | self.email: P2 (`None`); _state.adding: P2 | `super().clean` và `validate_email_unique` được stub | `self.email=None`, `adding=False` | `self.email is None`; `validate_email_unique(None, exclude_user=user)` | Đúng như kết quả mong đợi | Pass |
