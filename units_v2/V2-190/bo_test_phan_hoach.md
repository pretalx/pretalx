# V2-190 · `validate_email_unique` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/validators.py` (dòng 8–27)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_190_validate_email_unique.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``email``, ``exclude_user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `email` | P1: chưa tồn tại trong tập người dùng còn lại (không phân biệt hoa/thường) → không lỗi | P2: đã tồn tại trong tập người dùng còn lại (khớp chính xác hoặc khác hoa/thường) → `ValidationError` cho trường `"email"` | không có biên số – chỉ phân hoạch |
| `exclude_user` | P1: `None` (mặc định) → kiểm tra toàn bộ `User`; P2: đối tượng có `pk` → loại trừ bản ghi `pk=exclude_user.pk` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-190-BB-01 | `email`: P1; `exclude_user`: P1 | DB giả có `[User(pk=1, email="alice@example.com")]` | `validate_email_unique("bob@example.com")` | Trả về `None` (không lỗi) | Đúng như kết quả mong đợi | Pass |
| V2-190-BB-02 | `email`: P2 (khớp chính xác); `exclude_user`: P1 | DB giả có `[User(pk=1, email="alice@example.com")]` | `validate_email_unique("alice@example.com")` | Ném `ValidationError` với khóa `"email"` | Đúng như kết quả mong đợi | Pass |
| V2-190-BB-03 | `email`: P2 (khác hoa/thường); `exclude_user`: P1 | DB giả có `[User(pk=1, email="alice@example.com")]` | `validate_email_unique("ALICE@EXAMPLE.COM")` | Ném `ValidationError` với khóa `"email"` | Đúng như kết quả mong đợi | Pass |
| V2-190-BB-04 | `email`: P1 (chỉ trùng chính `exclude_user`); `exclude_user`: P2 | DB giả có `[User(pk=1, email="alice@example.com")]` | `validate_email_unique("alice@example.com", exclude_user=User(pk=1))` | Trả về `None` (không lỗi vì đã loại trừ `pk=1`) | Đúng như kết quả mong đợi | Pass |
| V2-190-BB-05 | `email`: P2 (trùng người dùng khác dù có `exclude_user`); `exclude_user`: P2 | DB giả có `[User(pk=1, email="alice@example.com"), User(pk=2, email="bob@example.com")]` | `validate_email_unique("bob@example.com", exclude_user=User(pk=1))` | Ném `ValidationError` với khóa `"email"` | Đúng như kết quả mong đợi | Pass |
