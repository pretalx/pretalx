# Kiểm thử Hộp đen hợp nhất — V2-037 (`BulkReview.post`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_037_BulkReview_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| POST['_submission'] | C1: code thuộc self.submissions (reviewable cho user) | C2: thiếu/rỗng; C3: code không tồn tại/không reviewable |
| Header HX-Request | H1: có (htmx); H2: không có | — |
| ReviewForm.is_valid() | V1: hợp lệ | V2: không hợp lệ (vd score ngoài choices) |
| Form.has_changed() | D1: True; D2: False | — |
| Review cũ của user cho submission | R1: chưa có; R2: đã có | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-037-BB-01` | Phân hoạch | POST['_submission']: C1; HX-Request: H2; is_valid: V1; has_changed: D1; review cũ: R1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=2, ABC-text='ok' | Tạo Review(user=U, submission=ABC) với score 2; message success saved; 302 tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-02` | Phân hoạch | POST['_submission']: C1; HX-Request: H1; is_valid: V1; has_changed: D2; review cũ: R2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3); U đã có review ABC score 1, text 'ok' | POST _submission='ABC', ABC-score_<C1>=1, ABC-text='ok' (giống hệt review cũ), header HX-Request: true | form.save() KHÔNG được gọi (review không đổi, số Review U-ABC vẫn 1); 200 render 'orga/review/bulk.html#bulk-review-row' với row.state='saved', row.submission=ABC | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-03` | Phân hoạch | POST['_submission']: C2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST {} (không htmx) | message error error_saving_changes; 302 redirect tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-04` | Phân hoạch | POST['_submission']: C3; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='NOPE', header HX-Request: true | HttpResponse 404 (body rỗng); không có message | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-05` | Phân hoạch | is_valid: V2; HX-Request: H2 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', ABC-score_<C1>=99 | Không lưu; message error error_saving_changes; 302 tới request.path | Đúng như kết quả mong đợi | **Pass** |
| `V2-037-BB-06` | Phân hoạch | is_valid: V2; HX-Request: H1 | event E trong giai đoạn review; user reviewer U; submission ABC reviewable; score category C1 (0..3) | POST _submission='ABC', score=99, HX-Request | 200 partial bulk-review-row với row.state='error', form.errors có field score; không lưu | Đúng như kết quả mong đợi | **Pass** |
