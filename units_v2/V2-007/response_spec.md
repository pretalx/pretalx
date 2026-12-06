# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-007` (`ProfilePictureField.clean`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/common/forms/fields.py`

Dưới đây là đặc tả Input / Output của unit `ProfilePictureField.clean` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-007 `ProfilePictureField.clean`
`common/forms/fields.py:291-350` · phương thức · V(G) 12

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `value` | tham số | dict `{action, file}` hoặc khác | không phải dict; dict |
| `action` | tham số | str, mặc định `"keep"` | `keep`; `remove`; `select_<pk>`; `upload`; giá trị khác |
| `file` | tham số | file tải lên hoặc rỗng | rỗng; có |
| phần mở rộng, kiểu MIME của file | tham số | str | là ảnh JPG/PNG/GIF/WebP; không phải |
| kích thước file | tham số | int (byte) | ≤ 10 MB; > 10 MB |
| `self.required` | self | bool | True; False |
| `self.current_picture` | self | ảnh hiện tại hoặc rỗng | có; không |
| `self.upload_only` | self | bool | True; False |
| ảnh theo `<pk>` | DB | `ProfilePicture` | thuộc người dùng; không tồn tại hoặc của người khác |

**Output**

| Điều kiện | Kết quả |
|---|---|
| `value` không phải dict | `None` |
| `keep`, bắt buộc và chưa có ảnh | `ValidationError` "Please provide a profile picture!" (`required`) |
| `keep`, trường hợp khác | `None` (giữ nguyên ảnh) |
| `remove`, bắt buộc | `ValidationError` "Please provide a profile picture!" |
| `remove`, không bắt buộc | `False` (xóa ảnh) |
| `select_<pk>` khi chỉ cho tải lên, hoặc `<pk>` không phải số, hoặc ảnh không thuộc người dùng | `ValidationError` "Invalid picture selection." |
| `select_<pk>` hợp lệ | Đối tượng ảnh đã chọn |
| `upload` không có file | `ValidationError` "No file was uploaded." |
| `upload`, phần mở rộng hoặc kiểu MIME không phải ảnh được phép | `ValidationError` "Please upload an image file (JPG, PNG, GIF, or WebP)." |
| `upload`, file lớn hơn 10 MB | `ValidationError` "Please do not upload files larger than 10 MB!" |
| `upload`, nội dung không phải ảnh hợp lệ | `ValidationError` |
| `upload` hợp lệ | Chính file đó |
| `action` khác các giá trị trên | `None` |

**Tùy chọn**
- Biên kích thước: đúng 10 MB hợp lệ; 10 MB + 1 byte lỗi.
