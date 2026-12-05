# Bộ kiểm thử Hộp đen hợp nhất — V2-088 (`ReviewSubmission.get_success_url`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_088_ReviewSubmission_get_success_url.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.request.POST.get("review_submit")`, `self.request.session.get(key)`, `unreviewed_submissions_for_user`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.request.POST.get("review_submit")` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: "save" → quay lại trang review bài hiện tại; P2: "skip_for_now" → chuyển bài tiếp theo và giữ [self.submission.pk] khi reset ignore; P3: "save_and_next" / None / giá trị khác → chuyển bài tiếp theo và reset ignore về [] | — | không có biên số – chỉ phân hoạch |
| `self.request.session.get(key)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: None hoặc [] (chưa bỏ qua bài nào); P2: danh sách PK không rỗng trùng tập new_ignored; P3: danh sách PK không rỗng khác tập new_ignored | — | không có biên số – chỉ phân hoạch |
| `unreviewed_submissions_for_user` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có bài chưa review ngoài ignored_submissions; P2: chỉ còn bài nằm trong ignored_submissions (tìm thấy lại sau khi reset ignore); P3: rỗng hoặc chỉ còn duy nhất self.submission khi skip_for_now | — | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-088-BB-01` | Phân hoạch | review_submit: P1 ("save") | submission.orga_urls.reviews="/orga/sub/1/reviews/" | POST={"review_submit": "save"}, session={} | Trả về "/orga/sub/1/reviews/", không gọi unreviewed_submissions_for_user, không ghi session | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-02` | Phân hoạch | review_submit: P3 ("save_and_next"); session: P1 (None); unreviewed: P1 | unreviewed có bài PK=2 ("/orga/sub/2/reviews/") | POST={"review_submit": "save_and_next"}, session={} | session["ev_ignored_reviews"] == [], trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-03` | Phân hoạch | review_submit: P2 ("skip_for_now"); session: P3 ([1, 2]); unreviewed: P2 | unreviewed có bài PK=2, submission.pk=1 | POST={"review_submit": "skip_for_now"}, session={"ev_ignored_reviews": [1, 2]} | Reset ignore về [1], tìm thấy bài PK=2, trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-04` | Phân hoạch | review_submit: P3 (None); session: P3 ([2]); unreviewed: P2 | unreviewed có bài PK=2 | POST={}, session={"ev_ignored_reviews": [2]} | Reset ignore về [], tìm thấy bài PK=2, trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-05` | Phân hoạch | review_submit: P2 ("skip_for_now"); session: P2 ([1]); unreviewed: P3 | unreviewed chỉ có bài PK=1 (submission.pk=1) | POST={"review_submit": "skip_for_now"}, session={"ev_ignored_reviews": [1]} | set(new_ignored) == set(ignored), không truy vấn lại, gọi messages.success, trả về "/orga/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-06` | Phân hoạch | review_submit: P3 ("save_and_next"); session: P1 ([]); unreviewed: P3 (rỗng) | unreviewed rỗng | POST={"review_submit": "save_and_next"}, session={"ev_ignored_reviews": []} | session["ev_ignored_reviews"] == [], gọi messages.success, trả về "/orga/reviews/" | Đúng như kết quả mong đợi | **Pass** |
