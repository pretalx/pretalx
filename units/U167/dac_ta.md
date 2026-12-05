### U167 `AddSpeakerForm.__init__`
`orga/forms/submission.py:96-133` · phương thức (khởi tạo) · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | số ngôn ngữ có tên < 2; ≥ 2 |
| `submission` | tham số | `Submission` hoặc `None` | — |
| `standalone` | tham số | bool | True; False |
| form đã gửi | — | — | đã gửi (bound); chưa |
| biến thể thư mời đã lưu | self | dict ngôn ngữ → `{subject, text}` | có cho ngôn ngữ sự kiện; không |

**Output** (cấu hình form)

| Điều kiện | Kết quả |
|---|---|
| Luôn luôn | `created_profile` = False; ô chọn diễn giả tìm kiếm qua URL tìm diễn giả của sự kiện |
| `standalone` | Không cho chọn diễn giả đã có (ghi chú "This speaker already exists."); mặc định gửi lời mời; mẫu = lời mời diễn giả độc lập |
| Không `standalone` | Mẫu = lời mời diễn giả mới |
| Sự kiện < 2 ngôn ngữ | Bỏ trường `locale` |
| ≥ 2 ngôn ngữ | `locale` có lựa chọn các ngôn ngữ, mặc định ngôn ngữ sự kiện |
| Form chưa gửi | Tiêu đề và nội dung thư mời mặc định = biến thể đã lưu, không có thì render từ mẫu (U359) |
