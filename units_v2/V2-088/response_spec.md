# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-088` (`ReviewSubmission.get_success_url`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewSubmission.get_success_url` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-088 `ReviewSubmission.get_success_url`
`orga/views/review.py:708-733` · phương thức · V(G) 5

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.request.POST.get("review_submit")` | trạng thái `self.request` | str \| None | `"save"`, `"skip_for_now"`, `"save_and_next"`, `None` / chuỗi khác |
| `self.request.session.get("<slug>_ignored_reviews")` | trạng thái `self.request` | list[int] \| None | `None` / `[]` (rỗng); danh sách PK đã bỏ qua không rỗng |
| `unreviewed_submissions_for_user(event, user)` | truy vấn đầu vào (stub) | QuerySet | còn bài chưa đánh giá ngoài danh sách bỏ qua; chỉ còn bài nằm trong danh sách bỏ qua; rỗng (không còn bài nào) |
| `self.submission` | trạng thái `self` | Submission | đối tượng có `.pk` và `.orga_urls.reviews` |
| `self.request.event` | trạng thái `self.request` | Event | đối tượng có `.slug` và `.orga_urls.reviews` |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `action == "save"` | Trả về `self.submission.orga_urls.reviews`, không thay đổi session |
| `action != "save"` và còn bài chưa đánh giá ngoài `ignored_submissions` | Cập nhật `session[key] = ignored_submissions` và trả về `next_submission.orga_urls.reviews` |
| `action != "save"`, hết bài ngoài `ignored_submissions`, tập `new_ignored` khác `ignored_submissions`, truy vấn lại tìm thấy bài | Cập nhật `session[key] = new_ignored` (`[self.submission.pk]` nếu `skip_for_now`, `[]` nếu khác) và trả về `next_submission.orga_urls.reviews` |
| `action != "save"`, sau khi kiểm tra/reset vẫn không còn bài chưa đánh giá | Cập nhật `session[key] = new_ignored`, gọi `messages.success(...)` và trả về `self.request.event.orga_urls.reviews` |
