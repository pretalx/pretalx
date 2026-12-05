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
- Mã unit: `U018`
- Tên unit: `get_mail_context`
- Loại: `hàm`
- Vị trí: `src/pretalx/mail/domain/context.py`, dòng `85`–`121` · Độ phức tạp (CC): `20`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  85 | def get_mail_context(*, safe_extra_context=None, **kwargs):
  86 |     """Resolve registered mail placeholders satisfied by ``kwargs`` and return
  87 |     them as a :class:`MailContext`, merged with ``safe_extra_context``.
  88 |     ``safe_extra_context`` values must be pre-sanitised. Only ``SafeString``,
  89 |     ``EmailAlternativeString``, ``UrlString``, and numeric types are permitted."""
  90 |     _validate_safe_extra_context(safe_extra_context)
  91 |     if safe_extra_context:
  92 |         safe_extra_context = {
  93 |             key: (
  94 |                 mark_safe(value.full())  # noqa: S308  -- urlman-built internal URL
  95 |                 if isinstance(value, UrlString)
  96 |                 else value
  97 |             )
  98 |             for key, value in safe_extra_context.items()
  99 |         }
 100 |     kwargs = {key: value for key, value in kwargs.items() if value is not None}
 101 |     event = kwargs.get("event")
 102 |     if "submission" in kwargs and "slot" not in kwargs:
 103 |         slot = kwargs["submission"].slot
 104 |         if slot and slot.start and slot.room:
 105 |             kwargs["slot"] = kwargs["submission"].slot
 106 |     degrade_account_links = "user" in kwargs and not recipient_account(kwargs["user"])
 107 |     registered = {}
 108 |     values = {}
 109 |     for _recv, placeholders in register_mail_placeholders.send(sender=event):
 110 |         placeholder_list = (
 111 |             placeholders if isinstance(placeholders, (list, tuple)) else [placeholders]
 112 |         )
 113 |         for placeholder in placeholder_list:
 114 |             if all(required in kwargs for required in placeholder.required_context):
 115 |                 if placeholder.account_required and degrade_account_links:
 116 |                     values[placeholder.identifier] = ""
 117 |                 else:
 118 |                     registered[placeholder.identifier] = placeholder
 119 |     if safe_extra_context:
 120 |         values.update(safe_extra_context)
 121 |     return MailContext(context_args=kwargs, placeholders=registered, values=values)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_mail_context(*, safe_extra_context=None, **kwargs)`
- Đường dẫn import: `pretalx.mail.domain.context`
- Hàm/phương thức được gọi: `MailContext`, `_validate_safe_extra_context`, `all`, `isinstance`, `kwargs.get`, `kwargs.items`, `mark_safe`, `recipient_account`, `register_mail_placeholders.send`, `safe_extra_context.items`, `value.full`, `values.update`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.safestring import mark_safe`
  - `from pretalx.mail.domain.recipient import recipient_account`
  - `from pretalx.mail.signals import register_mail_placeholders`
  - `from urlman import UrlString`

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

### U018 `get_mail_context`
`mail/domain/context.py:85-121` · hàm · CC 20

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
