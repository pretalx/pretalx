# Kiểm thử Hộp đen hợp nhất — V2-190 (`validate_email_unique`)

- **File nguồn:** `src/pretalx/person/validators.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_190_validate_email_unique.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Email | P1: chưa tồn tại trong tập người dùng còn lại (không phân biệt hoa/thường) → không lỗi | P2: đã tồn tại trong tập người dùng còn lại (khớp chính xác hoặc khác hoa/thường) → ValidationError cho trường "email" |
| Exclude_user | P1: None (mặc định) → kiểm tra toàn bộ User; P2: đối tượng có pk → loại trừ bản ghi pk=exclude_user.pk | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (5 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-190-BB-01` | Phân hoạch | email: P1; exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("bob@example.com") | Trả về None (không lỗi) | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-02` | Phân hoạch | email: P2 (khớp chính xác); exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("alice@example.com") | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-03` | Phân hoạch | email: P2 (khác hoa/thường); exclude_user: P1 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("ALICE@EXAMPLE.COM") | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-04` | Phân hoạch | email: P1 (chỉ trùng chính exclude_user); exclude_user: P2 | DB giả có [User(pk=1, email="alice@example.com")] | validate_email_unique("alice@example.com", exclude_user=User(pk=1)) | Trả về None (không lỗi vì đã loại trừ pk=1) | Đúng như kết quả mong đợi | **Pass** |
| `V2-190-BB-05` | Phân hoạch | email: P2 (trùng người dùng khác dù có exclude_user); exclude_user: P2 | DB giả có [User(pk=1, email="alice@example.com"), User(pk=2, email="bob@example.com")] | validate_email_unique("bob@example.com", exclude_user=User(pk=1)) | Ném ValidationError với khóa "email" | Đúng như kết quả mong đợi | **Pass** |
