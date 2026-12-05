# Bộ kiểm thử Hộp đen hợp nhất — V2-190 (`validate_email_unique`)

- **File nguồn:** `src/pretalx/person/validators.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_190_validate_email_unique.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `email`, `exclude_user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `email` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chưa tồn tại trong tập người dùng còn lại (không phân biệt hoa/thường) → không lỗi | P2: đã tồn tại trong tập người dùng còn lại (khớp chính xác hoặc khác hoa/thường) → ValidationError cho trường "email" | không có biên số – chỉ phân hoạch |
| `exclude_user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None (mặc định) → kiểm tra toàn bộ User; P2: đối tượng có pk → loại trừ bản ghi pk=exclude_user.pk | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-190-BB-01` | Phân hoạch | email: P1; exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("bob@example.com") | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-02` | Phân hoạch | email: P2 (khớp chính xác); exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("alice@example.com") | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-03` | Phân hoạch | email: P2 (khác hoa/thường); exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("ALICE@EXAMPLE.COM") | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-04` | Phân hoạch | email: P1 (chỉ trùng chính exclude_user); exclude_user: P2 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("alice@example.com", exclude_user=User(pk=1)) | Trả về None (không lỗi vì đã loại trừ pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-05` | Phân hoạch | email: P2 (trùng người dùng khác dù có exclude_user); exclude_user: P2 | DB giả có [User(pk=1, email="alice@example.com"), User(pk=2, email="bob@example.com")] | validate_email_unique("bob@example.com", exclude_user=User(pk=1)) | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
