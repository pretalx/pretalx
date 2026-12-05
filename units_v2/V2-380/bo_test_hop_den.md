# Bộ kiểm thử Hộp đen hợp nhất — V2-380 (`signed_up_submission_codes`)

- **File nguồn:** `src/pretalx/submission/domain/queries/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_380_signed_up_submission_codes.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `user.is_anonymous`, `event`, `danh sách mã từ signed_up_submissions_for_user(event`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `user.is_anonymous` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (người dùng ẩn danh); P2: False (người dùng đã đăng nhập) | - | không có biên số – chỉ phân hoạch (bool) |
| `event` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: đối tượng sự kiện hợp lệ | - | không có biên số – chỉ phân hoạch |
| `danh sách mã từ signed_up_submissions_for_user(event` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | user) | P1: rỗng []; P2: có >= 1 mã đề xuất | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-380-BB-01` | Phân hoạch | user.is_anonymous: P1; event: P1 | signed_up_submissions_for_user được stub | signed_up_submission_codes(event, user(is_anonymous=True)) | set(), không gọi signed_up_submissions_for_user | Đúng như kết quả mong đợi | **Pass** |
| `V2-380-BB-02` | Phân hoạch | user.is_anonymous: P2; event: P1; mã: P1 | signed_up_submissions_for_user trả về danh sách rỗng [] | signed_up_submission_codes(event, user(is_anonymous=False)) | set() | Đúng như kết quả mong đợi | **Pass** |
| `V2-380-BB-03` | Phân hoạch | user.is_anonymous: P2; event: P1; mã: P2 | signed_up_submissions_for_user trả về ["ABC123", "XYZ789"] | signed_up_submission_codes(event, user(is_anonymous=False)) | {"ABC123", "XYZ789"} | Đúng như kết quả mong đợi | **Pass** |
