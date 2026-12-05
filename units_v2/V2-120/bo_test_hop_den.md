# Bộ kiểm thử Hộp đen hợp nhất — V2-120 (`ReviewSubmission.form_valid`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_120_ReviewSubmission_form_valid.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.qform.is_valid()`, `self.tags_form`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.qform.is_valid()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | Q1: True | Q2: False (vd thiếu câu trả lời bắt buộc) | không có biên số – chỉ phân hoạch |
| `self.tags_form` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | T1: None (event không có tag / reviewer không được tag); T2: form hợp lệ | T3: form không hợp lệ | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (4 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U215-BB-01` | Phân hoạch | qform.is_valid: Q1; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E không có tag nào | POST hợp lệ | Review được lưu; qform.review == form.instance; Answer của Q1 gắn review được lưu; trả redirect (302) tới success url | Đúng như kết quả mong đợi | **Pass** |
| `U215-BB-02` | Phân hoạch | qform.is_valid: Q1; tags_form: T2 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag T, U là orga | POST hợp lệ, tags=[T] | Review lưu; ABC.tags chứa T; 302 | Đúng như kết quả mong đợi | **Pass** |
| `U215-BB-03` | Phân hoạch | qform.is_valid: Q2; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); reviewer question bắt buộc Q1; E không có tag nào | POST không có câu trả lời Q1 | message error error_saving_changes; trả form_invalid (200); không tạo Review, không lưu answer | Đúng như kết quả mong đợi | **Pass** |
| `U215-BB-04` | Phân hoạch | qform.is_valid: Q1; tags_form: T3 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag, U là orga | POST trả lời Q1 đầy đủ, tags=[id không tồn tại] | message error error_saving_changes; 200; không tạo Review | Đúng như kết quả mong đợi | **Pass** |
