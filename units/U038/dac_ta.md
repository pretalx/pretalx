### U038 `Submission.editable`
`submission/models/submission.py:352-393` · thuộc tính (cached) · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| sự kiện của bài | DB | — | chưa gắn (bài chưa lưu); có |
| hạn chót (loại bài, không thì CfP) | DB | datetime hoặc `None` | `None`; chưa qua; đã qua |
| trạng thái | DB | str | `DRAFT`; `SUBMITTED`; nhóm được chấp nhận; khác |
| mã truy cập | DB | — | không có; còn hiệu lực thời gian; hết hiệu lực |
| track / loại bài yêu cầu mã | DB | bool | — |
| tính năng `speakers_can_edit_submissions` | DB | bool | — |
| giai đoạn review đang hoạt động | DB | — | không có; cho / không cho diễn giả sửa |

**Output**: bool (hoặc giá trị falsy)

| Điều kiện | Kết quả |
|---|---|
| Bài chưa có sự kiện | `True` |
| Nháp, track hoặc loại bài yêu cầu mã mà không có mã còn hiệu lực | `False` |
| Nháp, còn lại | Đúng khi còn hạn hoặc có mã còn hiệu lực |
| Không phải nháp, tính năng tắt | `False` |
| `SUBMITTED` | Đúng khi còn hạn hoặc giai đoạn review cho diễn giả sửa (ngược lại falsy, có thể là `None`) |
| Khác | Đúng khi thuộc nhóm được chấp nhận |
