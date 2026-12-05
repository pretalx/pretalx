# U215 · `ReviewSubmission.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 679–691)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U215_ReviewSubmission_form_valid.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.qform.is_valid()`, `self.tags_form`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.qform.is_valid() | Q1: True | Q2: False (vd thiếu câu trả lời bắt buộc) | không có biên số – chỉ phân hoạch |
| self.tags_form | T1: None (event không có tag / reviewer không được tag); T2: form hợp lệ | T3: form không hợp lệ | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U215-BB-01 | qform.is_valid: Q1; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E không có tag nào | POST hợp lệ | Review được lưu; qform.review == form.instance; Answer của Q1 gắn review được lưu; trả redirect (302) tới success url | Đúng như kết quả mong đợi | Pass |
| U215-BB-02 | qform.is_valid: Q1; tags_form: T2 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag T, U là orga | POST hợp lệ, tags=[T] | Review lưu; ABC.tags chứa T; 302 | Đúng như kết quả mong đợi | Pass |
| U215-BB-03 | qform.is_valid: Q2; tags_form: T1 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); reviewer question bắt buộc Q1; E không có tag nào | POST không có câu trả lời Q1 | message error error_saving_changes; trả form_invalid (200); không tạo Review, không lưu answer | Đúng như kết quả mong đợi | Pass |
| U215-BB-04 | qform.is_valid: Q1; tags_form: T3 | event E trong review phase; reviewer U; submission ABC; ReviewForm hợp lệ (score=2); E có tag, U là orga | POST trả lời Q1 đầy đủ, tags=[id không tồn tại] | message error error_saving_changes; 200; không tạo Review | Đúng như kết quả mong đợi | Pass |
