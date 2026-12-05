### U292 `ReviewSubmission.qform`
`orga/views/review.py:620-631` · thuộc tính (cached) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| phương thức request | request | str | `POST`; khác |
| `self.object`, `self.read_only` | self | review, bool | — |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | Form câu hỏi đối tượng `reviewer` của sự kiện, gắn người dùng, review hiện tại, chế độ chỉ đọc |
| POST | Gắn dữ liệu và file POST |
| Khác | Không gắn dữ liệu |
