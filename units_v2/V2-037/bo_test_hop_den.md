# Bộ kiểm thử Hộp đen hợp nhất — V2-037 (`BulkReview.post`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_037_BulkReview_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `POST['_submission']`, `header HX-Request`, `ReviewForm.is_valid()`, `Input [self, request] → form.has_changed()`, `review cũ của user cho submission`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `POST['_submission']` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | C1: code thuộc self.submissions (reviewable cho user) | C2: thiếu/rỗng; C3: code không tồn tại/không reviewable | không có biên số – chỉ phân hoạch |
| `header HX-Request` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | H1: có (htmx); H2: không có | - | không có biên số – chỉ phân hoạch |
| `ReviewForm.is_valid()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | V1: hợp lệ | V2: không hợp lệ (vd score ngoài choices) | không có biên số – chỉ phân hoạch |
| `Input [self, request] → form.has_changed()` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | D1: True; D2: False | - | không có biên số – chỉ phân hoạch |
| `review cũ của user cho submission` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | R1: chưa có; R2: đã có | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U171-BB-01` | Phân hoạch | POST['_submission']: C1; HX-Request: H2; is_valid: V1; has_changed: D1; review cũ: R1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=2, ABC-text='ok' | Tạo Review(user=U, submission=ABC) với score 2; message success saved; 302 tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `U171-BB-02` | Phân hoạch | POST['_submission']: C1; HX-Request: H1; is_valid: V1; has_changed: D2; review cũ: R2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3); U đã có review ABC score 1, text 'ok' | POST _submission='ABC', ABC-score_<C1>=1, ABC-text='ok' (giống hệt review cũ), header HX-Request: true | form.save() KHÔNG được gọi (review không đổi, số Review U-ABC vẫn 1); 200 render 'orga/review/bulk.html#bulk-review-row' với row.state='saved', row.submission=ABC | Đúng như kết quả mong đợi | **Pass** |
| `U171-BB-03` | Phân hoạch | POST['_submission']: C2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST {} (không htmx) | message error error_saving_changes; 302 redirect tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `U171-BB-04` | Phân hoạch | POST['_submission']: C3; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='NOPE', header HX-Request: true | HttpResponse 404 (body rỗng); không có message | Đúng như kết quả mong đợi | **Pass** |
| `U171-BB-05` | Phân hoạch | is_valid: V2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=99 | Không lưu; message error error_saving_changes; 302 tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `U171-BB-06` | Phân hoạch | is_valid: V2; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', score=99, HX-Request | 200 partial bulk-review-row với row.state='error', form.errors có field score; không lưu | Đúng như kết quả mong đợi | **Pass** |
