# V2-088 · `ReviewSubmission.get_success_url` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/review.py` (dòng 708–733)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_088_ReviewSubmission_get_success_url.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.request.POST.get("review_submit")``, ``self.request.session.get(key)``, ``unreviewed_submissions_for_user``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.request.POST.get("review_submit")` | P1: `"save"` → quay lại trang review bài hiện tại; P2: `"skip_for_now"` → chuyển bài tiếp theo và giữ `[self.submission.pk]` khi reset ignore; P3: `"save_and_next"` / `None` / giá trị khác → chuyển bài tiếp theo và reset ignore về `[]` | — | không có biên số – chỉ phân hoạch |
| `self.request.session.get(key)` | P1: `None` hoặc `[]` (chưa bỏ qua bài nào); P2: danh sách PK không rỗng trùng tập `new_ignored`; P3: danh sách PK không rỗng khác tập `new_ignored` | — | không có biên số – chỉ phân hoạch |
| `unreviewed_submissions_for_user` | P1: có bài chưa review ngoài `ignored_submissions`; P2: chỉ còn bài nằm trong `ignored_submissions` (tìm thấy lại sau khi reset ignore); P3: rỗng hoặc chỉ còn duy nhất `self.submission` khi `skip_for_now` | — | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-088-BB-01 | `review_submit`: P1 (`"save"`) | `submission.orga_urls.reviews="/orga/sub/1/reviews/"` | `POST={"review_submit": "save"}`, `session={}` | Trả về `"/orga/sub/1/reviews/"`, không gọi `unreviewed_submissions_for_user`, không ghi session | Đúng như kết quả mong đợi | Pass |
| V2-088-BB-02 | `review_submit`: P3 (`"save_and_next"`); `session`: P1 (`None`); `unreviewed`: P1 | `unreviewed` có bài PK=2 (`"/orga/sub/2/reviews/"`) | `POST={"review_submit": "save_and_next"}`, `session={}` | `session["ev_ignored_reviews"] == []`, trả về `"/orga/sub/2/reviews/"` | Đúng như kết quả mong đợi | Pass |
| V2-088-BB-03 | `review_submit`: P2 (`"skip_for_now"`); `session`: P3 (`[1, 2]`); `unreviewed`: P2 | `unreviewed` có bài PK=2, `submission.pk=1` | `POST={"review_submit": "skip_for_now"}`, `session={"ev_ignored_reviews": [1, 2]}` | Reset ignore về `[1]`, tìm thấy bài PK=2, trả về `"/orga/sub/2/reviews/"` | Đúng như kết quả mong đợi | Pass |
| V2-088-BB-04 | `review_submit`: P3 (`None`); `session`: P3 (`[2]`); `unreviewed`: P2 | `unreviewed` có bài PK=2 | `POST={}`, `session={"ev_ignored_reviews": [2]}` | Reset ignore về `[]`, tìm thấy bài PK=2, trả về `"/orga/sub/2/reviews/"` | Đúng như kết quả mong đợi | Pass |
| V2-088-BB-05 | `review_submit`: P2 (`"skip_for_now"`); `session`: P2 (`[1]`); `unreviewed`: P3 | `unreviewed` chỉ có bài PK=1 (`submission.pk=1`) | `POST={"review_submit": "skip_for_now"}`, `session={"ev_ignored_reviews": [1]}` | `set(new_ignored) == set(ignored)`, không truy vấn lại, gọi `messages.success`, trả về `"/orga/reviews/"` | Đúng như kết quả mong đợi | Pass |
| V2-088-BB-06 | `review_submit`: P3 (`"save_and_next"`); `session`: P1 (`[]`); `unreviewed`: P3 (rỗng) | `unreviewed` rỗng | `POST={"review_submit": "save_and_next"}`, `session={"ev_ignored_reviews": []}` | `session["ev_ignored_reviews"] == []`, gọi `messages.success`, trả về `"/orga/reviews/"` | Đúng như kết quả mong đợi | Pass |
