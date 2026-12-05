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
- Mã unit: `V2-172`
- Tên unit: `send_transient`
- Loại: `hàm`
- Vị trí: `src/pretalx/mail/domain/send.py`, dòng `111`–`153` · Độ phức tạp (CC): `3`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 111 | def send_transient(mail, *, force_global_backend: bool = False) -> None:
 112 |     """Fire-and-forget delivery of an unsaved :class:`QueuedMail`. No
 113 |     row, no signals, no log entry.
 114 | 
 115 |     Async — renders the body synchronously and schedules
 116 |     :func:`task_send_transient`, which calls
 117 |     :func:`pretalx.mail.domain.smtp.deliver_payload`. The worker uses
 118 |     ``mail.event``'s SMTP for delivery, unless ``force_global_backend=True``
 119 |     (system mails: pin to global so delivery survives a broken event SMTP).
 120 |     Caller must set ``mail.to`` first. A broker outage is logged and
 121 |     swallowed; the in-memory ``mail.sent`` / ``mail.state`` flip is
 122 |     best-effort only.
 123 |     """
 124 |     if not mail._state.adding:
 125 |         raise RuntimeError("send_transient must not be called on a persisted mail")
 126 | 
 127 |     assert_rendered(mail.subject, mail.text, mail.text_html)
 128 | 
 129 |     recipients = to_recipients(mail.to)
 130 |     if not recipients:
 131 |         raise ValueError("send_transient called with empty mail.to")
 132 | 
 133 |     event = None if force_global_backend else mail.event
 134 |     try:
 135 |         mail_tasks.task_send_transient.apply_async(
 136 |             kwargs={
 137 |                 "to": recipients,
 138 |                 "subject": mail.prefixed_subject,
 139 |                 "body": delivery_text(mail),
 140 |                 "html": delivery_html(mail),
 141 |                 "reply_to": to_recipients(mail.reply_to),
 142 |                 "event_id": event.pk if event else None,
 143 |                 "cc": to_recipients(mail.cc),
 144 |                 "bcc": to_recipients(mail.bcc),
 145 |                 "attachments": mail.attachments,
 146 |             },
 147 |             ignore_result=True,
 148 |         )
 149 |     except (OSError, OperationalError):
 150 |         logger.exception("Failed to queue transient mail to %s", recipients)
 151 |         return
 152 |     mail.sent = now()
 153 |     mail.state = QueuedMailStates.SENT
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def send_transient(mail, *, force_global_backend: bool=False) -> None`
- Đường dẫn import: `pretalx.mail.domain.send`
- Hàm/phương thức được gọi: `RuntimeError`, `ValueError`, `assert_rendered`, `delivery_html`, `delivery_text`, `logger.exception`, `mail_tasks.task_send_transient.apply_async`, `now`, `to_recipients`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.timezone import now`
  - `from kombu.exceptions import OperationalError`
  - `from pretalx.mail import tasks as mail_tasks`
  - `from pretalx.mail.domain.render import assert_rendered`
  - `from pretalx.mail.domain.render import delivery_html`
  - `from pretalx.mail.domain.render import delivery_text`
  - `from pretalx.mail.domain.smtp import to_recipients`
  - `from pretalx.mail.enums import QueuedMailStates`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time)
- Driver gọi trực tiếp: `from pretalx.mail.domain.send import send_transient; send_transient(...)`
- Số lời gọi cần thay bằng stub: `6` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): assert_rendered, to_recipients, mail_tasks.task_send_transient.apply_async, delivery_text, delivery_html | hàm/lớp/biến cùng module (thay bằng stub): logger.exception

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

### V2-172 `send_transient`
`mail/domain/send.py:111-153` · hàm · CC 3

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
