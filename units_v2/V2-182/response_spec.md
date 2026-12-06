# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-182` (`ReviewSubmission.post`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/orga/views/review.py`

Dưới đây là đặc tả Input / Output của unit `ReviewSubmission.post` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-182 `ReviewSubmission.post`
`orga/views/review.py:693-706` · phương thức · V(G) 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `review_submit` | request (POST) | str | `abstain`; `skip_for_now`; khác / thiếu (`save`) |
| danh sách bỏ qua trong phiên | phiên | list | chưa có; có |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `abstain` | Tạo review rỗng nếu chưa có; chuyển hướng tới trang tiếp theo |
| `skip_for_now` | Thêm bài vào danh sách `<slug>_ignored_reviews` trong phiên; chuyển hướng tới trang tiếp theo |
| Còn lại | Xử lý lưu review bình thường |
