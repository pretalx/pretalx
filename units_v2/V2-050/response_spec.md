# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-050` (`ProfilePictureWidget.picture_options`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/widgets.py`

Dưới đây là đặc tả Input / Output của unit `ProfilePictureWidget.picture_options` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-050 `ProfilePictureWidget.picture_options`
`common/forms/widgets.py:699-745` · thuộc tính (cached) · V(G) 6

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `self.current_picture` | self | ảnh hoặc rỗng | rỗng; có nhưng không có file; có file |
| `self.user` | self | `User` hoặc rỗng | có; không |
| `self.upload_only` | self | bool | True; False |
| các ảnh của người dùng | DB | list `ProfilePicture` | rỗng; có ảnh (chỉ xét ảnh có file) |
| số sự kiện dùng mỗi ảnh | DB | int | 0; 1; > 1 |
| ảnh thu nhỏ | DB | URL hoặc rỗng | có; không |

**Output**: dict `{current_picture, other_pictures}`

| Điều kiện | Kết quả |
|---|---|
| Có ảnh hiện tại có file | `current_picture` = `{pk, url, thumbnail_url}`; `thumbnail_url` là ảnh thu nhỏ, không có thì dùng `url` |
| Không có | `current_picture` = `None` |
| Không có người dùng, hoặc chỉ cho tải lên | `other_pictures` = `[]` |
| Còn lại | `other_pictures` = mọi ảnh có file của người dùng, mới cập nhật trước; mỗi ảnh có `pk`, `url`, `thumbnail_url`, `label`, `is_current` |
| Ảnh dùng ở đúng 1 sự kiện | `label` = tên sự kiện đó |
| Ảnh dùng ở > 1 sự kiện | `label` = "<n> events" |
| Ảnh không dùng ở sự kiện nào | `label` = `""` |
| Ảnh trùng ảnh hiện tại | `is_current` truthy |
