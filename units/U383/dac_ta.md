### U383 `ProfilePictureMixin.avatar_url`
`person/models/picture.py:41-50` · thuộc tính (cached) · CC 2

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ảnh đại diện | DB | `ProfilePicture` hoặc `None` | có; không |

**Output**

| Điều kiện | Kết quả |
|---|---|
| Có ảnh | URL avatar tương đối của ảnh |
| Không | `None` |
