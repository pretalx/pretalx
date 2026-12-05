### U265 `SubmissionsEditView.signup_enabled`
`cfp/views/user.py:497-504` · thuộc tính (cached, đưa vào context) · CC 3

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| cờ `attendee_signup` | cấu hình | bool | True; False |
| `self.object.requires_signup` | DB | bool | True; False |
| `self.object.state` | DB | enum | thuộc nhóm đã chấp nhận (accepted, confirmed); trạng thái khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Cờ tắt | Falsy |
| Bài không yêu cầu đăng ký | Falsy |
| Bài chưa được chấp nhận | Falsy |
| Cả ba điều kiện đúng | Truthy |
