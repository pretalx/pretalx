# Câu trả lời AI — Bước 1: Đặc tả Unit `V2-003` (`SpeakerProfileForm.__init__`)

> Phản hồi cho [prompt_dac_ta.md](./prompt_dac_ta.md) · Tệp nguồn: `src/pretalx/person/interfaces/forms/profile.py`

Dưới đây là đặc tả Input / Output của unit `SpeakerProfileForm.__init__` rút ra từ mã nguồn và ngữ cảnh được cung cấp:

### V2-003 `SpeakerProfileForm.__init__`
`person/interfaces/forms/profile.py:31-150` · phương thức · V(G) 16

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| `event` | tham số | `Event` | có 1 ngôn ngữ; > 1 ngôn ngữ |
| `instance` | kwargs | `SpeakerProfile` hoặc `None` | không có; mới; đã lưu (có / không có tên, ảnh, tiểu sử, tài khoản) |
| `name` | tham số | str hoặc `None` | — |
| `with_email`, `essential_only`, `is_orga` | tham số | bool | True; False |
| ngôn ngữ tài khoản | DB | str | thuộc / không thuộc ngôn ngữ sự kiện |
| cấu hình trường CfP | DB | dict | có; không |
| tiểu sử ở hồ sơ khác của người dùng | DB | list | rỗng; có |
| dữ liệu gắn | tham số | — | không; hợp lệ; lỗi ở `availabilities` |

**Output**: form hồ sơ diễn giả

| Điều kiện | Kết quả |
|---|---|
| Trường `name` | Giá trị đầu: tên hồ sơ, không có thì `name`, không có thì tên tài khoản; khóa khi chỉ đọc |
| Có `with_email`, có `instance`, không `essential_only` | Có trường email; tài khoản có email thì làm placeholder và gợi ý "để trống để dùng email tài khoản" |
| Còn lại | Không có trường email |
| `is_orga`, không `essential_only`, có `instance`, sự kiện > 1 ngôn ngữ | Có trường ngôn ngữ; lựa chọn đầu "Automatic (<ngôn ngữ tài khoản, không hợp lệ thì của sự kiện>)" |
| Còn lại | Không có trường ngôn ngữ |
| Có trường ảnh | Gắn tài khoản, ảnh hiện tại (chỉ khi hồ sơ đã lưu), chỉ cho tải lên nếu `is_orga` |
| Có cấu hình trường | Sắp thứ tự trường theo cấu hình |
| Không | Đặt nhãn trường theo CfP |
| Có tài khoản, không `is_orga`, không chỉ đọc, tiểu sử trống, có tiểu sử ở hồ sơ khác | Ô tiểu sử kèm gợi ý từ hồ sơ khác |
| Không `is_orga` | Không có trường ghi chú nội bộ |
| Dữ liệu gắn có lỗi ở `availabilities` | Dữ liệu lịch rảnh bị thay bằng giá trị ban đầu |
