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
- Mã unit: `U284`
- Tên unit: `render_to_mail`
- Loại: `hàm`
- Vị trí: `src/pretalx/mail/domain/render.py`, dòng `61`–`102` · Độ phức tạp (CC): `3`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  61 | def render_to_mail(
  62 |     *,
  63 |     subject_template,
  64 |     text_template,
  65 |     event=None,
  66 |     locale=None,
  67 |     safe_extra_context=None,
  68 |     context_kwargs=None,
  69 | ):
  70 |     """Render raw subject/text strings against the placeholder context
  71 |     and return an unsaved :class:`QueuedMail`. Use this for ad-hoc
  72 |     content (system mails, on-the-fly invitations); for organiser-managed
  73 |     :class:`MailTemplate`s, prefer :func:`render_template_to_mail`.
  74 | 
  75 |     ``event`` may be ``None`` for global system mails (password resets,
  76 |     organiser team invites). If set, it is injected into the context.
  77 | 
  78 |     Recipient and envelope fields (``to``, ``reply_to``, ``bcc``,
  79 |     ``template``) are not rendering inputs and are left for the caller
  80 |     to set on the returned mail before persisting or dispatching.
  81 |     """
  82 |     context_kwargs = {**(context_kwargs or {}), "event": event}
  83 |     with override(locale):
  84 |         context = get_mail_context(
  85 |             safe_extra_context=safe_extra_context, **context_kwargs
  86 |         )
  87 |         try:
  88 |             subject = format_map(subject_template, context, mode=MODE_PLAIN)
  89 |             text = format_map(text_template, context, mode=MODE_PLAIN)
  90 |             text_html = render_mail_body(
  91 |                 format_map(text_template, context, mode=MODE_HTML)
  92 |             )
  93 |         except KeyError as e:
  94 |             raise SendMailException(
  95 |                 f"Experienced KeyError when rendering email text: {e!s}"
  96 |             ) from e
  97 | 
  98 |         subject = FormattedString(truncate_subject(subject))
  99 | 
 100 |         return QueuedMail(
 101 |             event=event, subject=subject, text=text, text_html=text_html, locale=locale
 102 |         )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def render_to_mail(*, subject_template, text_template, event=None, locale=None, safe_extra_context=None, context_kwargs=None)`
- Đường dẫn import: `pretalx.mail.domain.render`
- Hàm/phương thức được gọi: `FormattedString`, `QueuedMail`, `SendMailException`, `format_map`, `get_mail_context`, `override`, `render_mail_body`, `truncate_subject`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import override`
  - `from pretalx.common.exceptions import SendMailException`
  - `from pretalx.common.templatetags.rich_text import render_mail_body`
  - `from pretalx.common.text.formatting import FormattedString`
  - `from pretalx.common.text.formatting import MODE_HTML`
  - `from pretalx.common.text.formatting import MODE_PLAIN`
  - `from pretalx.common.text.formatting import format_map`
  - `from pretalx.mail.domain.context import get_mail_context`
  - `from pretalx.mail.models import QueuedMail`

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

### U284 `render_to_mail`
`mail/domain/render.py:61-102` · hàm · CC 3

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
