# Kiểm thử Hộp đen hợp nhất — V2-088 (`ReviewSubmission.get_success_url`)

- **File nguồn:** `src/pretalx/orga/views/review.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_088_ReviewSubmission_get_success_url.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.request.POST.get("review_submit") | P1: "save" → quay lại trang review bài hiện tại; P2: "skip_for_now" → chuyển bài tiếp theo và giữ [self.submission.pk] khi reset ignore; P3: "save_and_next" / None / giá trị khác → chuyển bài tiếp theo và reset ignore về [] | — |
| Self.request.session.get(key) | P1: None hoặc [] (chưa bỏ qua bài nào); P2: danh sách PK không rỗng trùng tập new_ignored; P3: danh sách PK không rỗng khác tập new_ignored | — |
| Unreviewed_submissions_for_user | P1: có bài chưa review ngoài ignored_submissions; P2: chỉ còn bài nằm trong ignored_submissions (tìm thấy lại sau khi reset ignore); P3: rỗng hoặc chỉ còn duy nhất self.submission khi skip_for_now | — |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-088-BB-01` | Phân hoạch | review_submit: P1 ("save") | submission.orga_urls.reviews="/orga/sub/1/reviews/" | POST={"review_submit": "save"}, session={} | Trả về "/orga/sub/1/reviews/", không gọi unreviewed_submissions_for_user, không ghi session | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-02` | Phân hoạch | review_submit: P3 ("save_and_next"); session: P1 (None); unreviewed: P1 | unreviewed có bài PK=2 ("/orga/sub/2/reviews/") | POST={"review_submit": "save_and_next"}, session={} | session["ev_ignored_reviews"] == [], trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-03` | Phân hoạch | review_submit: P2 ("skip_for_now"); session: P3 ([1, 2]); unreviewed: P2 | unreviewed có bài PK=2, submission.pk=1 | POST={"review_submit": "skip_for_now"}, session={"ev_ignored_reviews": [1, 2]} | Reset ignore về [1], tìm thấy bài PK=2, trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-04` | Phân hoạch | review_submit: P3 (None); session: P3 ([2]); unreviewed: P2 | unreviewed có bài PK=2 | POST={}, session={"ev_ignored_reviews": [2]} | Reset ignore về [], tìm thấy bài PK=2, trả về "/orga/sub/2/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-05` | Phân hoạch | review_submit: P2 ("skip_for_now"); session: P2 ([1]); unreviewed: P3 | unreviewed chỉ có bài PK=1 (submission.pk=1) | POST={"review_submit": "skip_for_now"}, session={"ev_ignored_reviews": [1]} | set(new_ignored) == set(ignored), không truy vấn lại, gọi messages.success, trả về "/orga/reviews/" | Đúng như kết quả mong đợi | **Pass** |
| `V2-088-BB-06` | Phân hoạch | review_submit: P3 ("save_and_next"); session: P1 ([]); unreviewed: P3 (rỗng) | unreviewed rỗng | POST={"review_submit": "save_and_next"}, session={"ev_ignored_reviews": []} | session["ev_ignored_reviews"] == [], gọi messages.success, trả về "/orga/reviews/" | Đúng như kết quả mong đợi | **Pass** |
