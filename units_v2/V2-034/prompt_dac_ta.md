# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy đọc mã nguồn của **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 và viết **bảng đặc tả hành vi** cho unit đó.

- Dự án: **pretalx** (hệ thống quản lý hội nghị viết bằng Python và Django).
- Dự án không có sẵn tài liệu mô tả chi tiết cho từng hàm. Bạn cần đọc mã nguồn để rút ra **unit làm gì** (với đầu vào nào thì cho ra kết quả nào), **không** kể lại từng câu lệnh bên trong.

---

# 2. KHÁI NIỆM VÀ QUY ƯỚC

- **Unit (đơn vị kiểm thử)**: một hàm riêng lẻ, một phương thức của lớp (`class`), một thuộc tính tự tính (`@property` / `@cached_property`), hoặc hàm khởi tạo đối tượng (`__init__`).
- **Input**: chỉ gồm các dữ liệu **truyền từ bên ngoài vào** unit để quyết định kết quả (tuyệt đối **không** đưa biến cục bộ khai báo hoặc tính toán bên trong thân hàm vào bảng Input). Các nguồn Input hợp lệ gồm:
  - `tham số`: giá trị truyền trực tiếp trong dấu ngoặc của hàm/phương thức.
  - `self`: thuộc tính trạng thái đầu vào đã có sẵn trên đối tượng trước khi gọi.
  - `DB` / `cấu hình` / `request` / `môi trường`: dữ liệu hệ thống gắn trực tiếp với đối tượng/yêu cầu truyền vào (ví dụ sự kiện, thời gian hiện tại, ngôn ngữ).
- **Kiểu dữ liệu & định dạng chuẩn trong bảng Input**: luôn ghi rõ kiểu cụ thể (`int`, `float` / `Decimal` 2 chữ số sau dấu phẩy, `str`, `bool`, `list`/`set`/`dict`, `date` dạng `YYYY-MM-DD`, `datetime` dạng `YYYY-MM-DD HH:MM:SS`, `Enum`, `Model` hoặc `None`).
- **Miền giá trị**: các nhóm giá trị mà unit xử lý khác nhau (ví dụ: không có giá trị `None`, chuỗi rỗng, nhỏ hơn 0, bằng 0, lớn hơn 0; hoặc trước hạn chót, đúng hạn chót, quá hạn chót). Đây là cơ sở để chia nhóm kiểm thử hộp đen ở bước sau.
- **Output**: mọi kết quả có thể xảy ra ứng với từng điều kiện của Input, gồm:
  - Giá trị hàm trả về.
  - Lỗi (ngoại lệ) được ném ra (ghi rõ tên lỗi, ví dụ `ValidationError`, `Http404`, `KeyError`).
  - Thay đổi dữ liệu bên ngoài (ghi vào cơ sở dữ liệu, sửa thuộc tính, gửi email).
- **Precondition**: điều kiện bắt buộc phải thỏa trước khi gọi unit (nếu có).
- **Thứ tự ưu tiên**: các dòng trong bảng Output phải phủ hết mọi trường hợp có thể xảy ra. Nếu nhiều dòng cùng thỏa một lúc, **dòng đứng trước được ưu tiên áp dụng**.
- **Ký hiệu thống nhất**:
  - `"rỗng"`: các giá trị mang nghĩa trống hoặc sai giống nhau khi unit kiểm tra (`None`, `""`, `[]`, `0`).
  - `"—"`: không áp dụng hoặc không cần tách thêm.
  - Rút gọn thông báo dài bằng `"…"` khi phần sau không làm đổi kết quả phân biệt.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin unit
- Mã unit: `V2-034`
- Tên unit: `MailSettingsForm.clean`
- Loại: `phương thức`
- Vị trí: `src/pretalx/mail/interfaces/forms/config.py`, dòng `92`–`146` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  92 |     def clean(self):
  93 |         data = self.cleaned_data
  94 |         password = data.get("smtp_password")
  95 |         if password == ENCRYPTED_PASSWORD_PLACEHOLDER or (
  96 |             not password and data.get("smtp_username")
  97 |         ):
  98 |             data["smtp_password"] = self.stored_password
  99 | 
 100 |         if not data.get("smtp_use_custom"):
 101 |             # We don't need to validate all the rest when we don't use a custom email server
 102 |             return data
 103 | 
 104 |         if not data.get("smtp_host"):
 105 |             self.add_error(
 106 |                 "smtp_host",
 107 |                 ValidationError(
 108 |                     self.fields["smtp_host"].error_messages["required"], code="required"
 109 |                 ),
 110 |             )
 111 |         if not data.get("mail_from"):
 112 |             self.add_error(
 113 |                 "mail_from",
 114 |                 ValidationError(
 115 |                     _(
 116 |                         "You have to provide a sender address if you use a custom SMTP server."
 117 |                     )
 118 |                 ),
 119 |             )
 120 |         if data.get("smtp_use_tls") and data.get("smtp_use_ssl"):
 121 |             self.add_error(
 122 |                 "smtp_use_tls",
 123 |                 ValidationError(
 124 |                     _(
 125 |                         "You can activate either SSL or STARTTLS security, but not both at the same time."
 126 |                     )
 127 |                 ),
 128 |             )
 129 |         uses_encryption = data.get("smtp_use_tls") or data.get("smtp_use_ssl")
 130 |         localhost_names = [
 131 |             "127.0.0.1",
 132 |             "::1",
 133 |             "[::1]",
 134 |             "localhost",
 135 |             "localhost.localdomain",
 136 |         ]
 137 |         if not uses_encryption and data.get("smtp_host") not in localhost_names:
 138 |             self.add_error(
 139 |                 "smtp_host",
 140 |                 ValidationError(
 141 |                     _(
 142 |                         "You have to activate either SSL or STARTTLS security if you use a non-local mailserver due to data protection reasons. "
 143 |                         "Your administrator can add an instance-wide bypass. If you use this bypass, please also adjust your Privacy Policy."
 144 |                     )
 145 |                 ),
 146 |             )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def clean(self)`
- Đường dẫn import: `pretalx.mail.interfaces.forms.config`
- Thuộc lớp: `MailSettingsForm(ReadOnlyFlag, PretalxI18nFormMixin, JsonSubfieldMixin, forms.Form)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.add_error`, `self.cleaned_data`, `self.fields`, `self.stored_password`
- Hàm/phương thức được gọi: `ValidationError`, `_`, `data.get`, `self.add_error`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.core.exceptions import ValidationError`
  - `from django.utils.translation import gettext_lazy as _`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.mail.interfaces.forms.config import MailSettingsForm; MailSettingsForm.clean(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `0` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức/thuộc tính của self/cls (đối tượng giả): self.add_error

---

# 4. YÊU CẦU ĐỐI VỚI ĐẶC TẢ

1. Mô tả **unit làm gì**, tuyệt đối **không** nhắc tới số dòng lệnh, tên biến tạm bên trong hàm, hay câu lệnh `if`/`else`.
2. Liệt kê **đầy đủ** các biến đầu vào truyền từ bên ngoài vào bảng **Input** (kèm đúng kiểu dữ liệu); **không** đưa biến cục bộ khai báo bên trong thân hàm vào bảng Input.
3. Mỗi dòng ở bảng **Output** phải rõ điều kiện và rõ kết quả; không viết chung chung như *"xử lý bình thường"* hay *"tùy trường hợp"*.
4. Nếu khi đọc mã phát hiện **điểm bất thường nghi ngờ có lỗi** (ví dụ: không kiểm tra giá trị `None`, có thể văng lỗi `KeyError`/`TypeError`, hoặc xử lý trái với thông báo mô tả), ghi rõ vào mục **Ghi chú**.
5. Viết tiếng Việt rõ ràng, mạch lạc; giữ nguyên tên biến/trường/lỗi của Python trong cặp dấu `` `...` ``.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc chữ ký hàm, toàn bộ mã nguồn ở mục 3.2 và ngữ cảnh ở mục 3.3.
2. Ghi lại mọi nguồn dữ liệu unit đọc vào để lập bảng **Input** và chia rõ miền giá trị của từng nguồn.
3. Lần theo logic từ trên xuống dưới để lập bảng **Output** gồm từng điều kiện và kết quả tương ứng theo đúng thứ tự ưu tiên.
4. Kiểm tra lại xem còn tổ hợp đầu vào nào bị sót hoặc trùng lặp không; ghi các lưu ý hoặc lỗi nghi ngờ vào mục **Ghi chú**.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

Trình bày đúng mẫu sau:

### V2-034 `MailSettingsForm.clean`
`mail/interfaces/forms/config.py:92-146` · phương thức · CC 7

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ... | ... | ... | ... |

**Output**: <kiểu trả về hoặc mô tả ngắn>

| Điều kiện | Kết quả |
|---|---|
| ... | ... |

**Precondition / Ghi chú** (chỉ ghi nếu có Precondition, điểm bất thường, hoặc tác dụng phụ):
- ...

---

# 7. LƯU Ý

- Chỉ suy luận từ mã nguồn và ngữ cảnh được cấp ở mục 3; không tự đoán thêm chức năng không có trong mã.
- Không tham khảo hoặc nhắc tới bộ test có sẵn của dự án (`src/tests/`).
