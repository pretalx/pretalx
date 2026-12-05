# U171 · `BulkReview.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 342–375)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U171_BulkReview_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `POST['_submission']`, `header HX-Request`, `ReviewForm.is_valid()`, `Input [self, request] → form.has_changed()`, `review cũ của user cho submission`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| POST['_submission'] | C1: code thuộc self.submissions (reviewable cho user) | C2: thiếu/rỗng; C3: code không tồn tại/không reviewable | không có biên số – chỉ phân hoạch |
| header HX-Request | H1: có (htmx); H2: không có | - | không có biên số – chỉ phân hoạch |
| ReviewForm.is_valid() | V1: hợp lệ | V2: không hợp lệ (vd score ngoài choices) | không có biên số – chỉ phân hoạch |
| Input [self, request] → form.has_changed() | D1: True; D2: False | - | không có biên số – chỉ phân hoạch |
| review cũ của user cho submission | R1: chưa có; R2: đã có | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U171-BB-01 | POST['_submission']: C1; HX-Request: H2; is_valid: V1; has_changed: D1; review cũ: R1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=2, ABC-text='ok' | Tạo Review(user=U, submission=ABC) với score 2; message success saved; 302 tới request.path | Đúng như kết quả mong đợi | Pass |
| U171-BB-02 | POST['_submission']: C1; HX-Request: H1; is_valid: V1; has_changed: D2; review cũ: R2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3); U đã có review ABC score 1, text 'ok' | POST _submission='ABC', ABC-score_<C1>=1, ABC-text='ok' (giống hệt review cũ), header HX-Request: true | form.save() KHÔNG được gọi (review không đổi, số Review U-ABC vẫn 1); 200 render 'orga/review/bulk.html#bulk-review-row' với row.state='saved', row.submission=ABC | Đúng như kết quả mong đợi | Pass |
| U171-BB-03 | POST['_submission']: C2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST {} (không htmx) | message error error_saving_changes; 302 redirect tới request.path | Đúng như kết quả mong đợi | Pass |
| U171-BB-04 | POST['_submission']: C3; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='NOPE', header HX-Request: true | HttpResponse 404 (body rỗng); không có message | Đúng như kết quả mong đợi | Pass |
| U171-BB-05 | is_valid: V2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=99 | Không lưu; message error error_saving_changes; 302 tới request.path | Đúng như kết quả mong đợi | Pass |
| U171-BB-06 | is_valid: V2; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', score=99, HX-Request | 200 partial bulk-review-row với row.state='error', form.errors có field score; không lưu | Đúng như kết quả mong đợi | Pass |
