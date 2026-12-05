### U146 `reorder_speakers`
`submission/domain/submission.py:526-550` · hàm · CC 8

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `submission` | tham số | `Submission` | — |
| `role_ids` | tham số | list str | rỗng; mọi id thuộc bài; có id không thuộc bài; cùng thứ tự cũ; khác thứ tự |
| `person`, `orga` | tham số | — | — |

**Output**: `None`

| Điều kiện | Kết quả |
|---|---|
| Có id không thuộc bài | `ValueError` "Unknown speaker role: '<id>'" |
| Còn lại | Vị trí mỗi vai trò = chỉ số trong `role_ids`; lưu vị trí |
| — Thứ tự tên diễn giả đổi | Ghi nhật ký `pretalx.submission.speakers.reorder` với thứ tự cũ và mới |
| — Không đổi | Không ghi nhật ký |
