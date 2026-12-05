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
- Mã unit: `V2-033`
- Tên unit: `send_draft`
- Loại: `hàm`
- Vị trí: `src/pretalx/mail/domain/send.py`, dòng `53`–`108` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  53 | def send_draft(mail, *, requestor=None, orga: bool = True) -> None:
  54 |     """Hand a saved DRAFT :class:`QueuedMail` to the worker for delivery.
  55 | 
  56 |     Requires ``mail.pk``; for unsaved mails see :func:`send_transient`.
  57 |     """
  58 |     if mail._state.adding:
  59 |         raise RuntimeError("send_draft requires a persisted mail")
  60 | 
  61 |     if mail.state in (QueuedMailStates.SENT, QueuedMailStates.SENDING):
  62 |         raise ValidationError(
  63 |             _("This email has been sent already. It cannot be sent again.")
  64 |         )
  65 | 
  66 |     event = mail.event
  67 | 
  68 |     with transaction.atomic():
  69 |         if event:
  70 |             queuedmail_pre_send.send_robust(sender=event, mail=mail)
  71 | 
  72 |         if mail.sent is not None or mail.state in (
  73 |             QueuedMailStates.SENT,
  74 |             QueuedMailStates.SENDING,
  75 |         ):
  76 |             # A pre_send signal handler does the sending; nothing left to do.
  77 |             if mail.sent and mail.state != QueuedMailStates.SENT:
  78 |                 mail.state = QueuedMailStates.SENT
  79 |                 mail.save(update_fields=["state", "sent"])
  80 |             return
  81 | 
  82 |         mail.state = QueuedMailStates.SENDING
  83 |         mail.error_data = None
  84 |         mail.error_timestamp = None
  85 |         mail.save(update_fields=["state", "error_data", "error_timestamp"])
  86 | 
  87 |     # Dispatch outside the atomic block so the worker observes the
  88 |     # SENDING row instead of racing the commit. Do not move this back
  89 |     # inside the transaction.
  90 |     try:
  91 |         task_send_draft.apply_async(args=[mail.pk], ignore_result=True)
  92 |     except (OSError, OperationalError) as exc:
  93 |         mail.mark_failed(exc)
  94 |         return
  95 | 
  96 |     mail.log_action(
  97 |         "pretalx.mail.sent",
  98 |         person=requestor,
  99 |         orga=orga,
 100 |         data={
 101 |             "to_speakers": [
 102 |                 (speaker.pk, speaker.effective_email)
 103 |                 for speaker in mail.to_speakers.select_related("user")
 104 |             ]
 105 |         },
 106 |     )
 107 |     if event:
 108 |         queuedmail_post_send.send_robust(sender=event, mail=mail)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def send_draft(mail, *, requestor=None, orga: bool=True) -> None`
- Đường dẫn import: `pretalx.mail.domain.send`
- Hàm/phương thức được gọi: `RuntimeError`, `ValidationError`, `_`, `mail.log_action`, `mail.mark_failed`, `mail.save`, `mail.to_speakers.select_related`, `queuedmail_post_send.send_robust`, `queuedmail_pre_send.send_robust`, `task_send_draft.apply_async`, `transaction.atomic`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.core.exceptions import ValidationError`
  - `from django.db import transaction`
  - `from django.utils.translation import gettext_lazy as _`
  - `from kombu.exceptions import OperationalError`
  - `from pretalx.mail.enums import QueuedMailStates`
  - `from pretalx.mail.signals import queuedmail_post_send`
  - `from pretalx.mail.signals import queuedmail_pre_send`
  - `from pretalx.mail.tasks import task_send_draft`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.mail.domain.send import send_draft; send_draft(...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): task_send_draft.apply_async, queuedmail_post_send.send_robust, queuedmail_pre_send.send_robust | truy cập CSDL qua ORM/transaction (thay bằng stub): transaction.atomic | gọi trên tham số đầu vào (driver truyền đối tượng giả): mail.log_action, mail.save, mail.mark_failed, mail.to_speakers.select_related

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

### V2-033 `send_draft`
`mail/domain/send.py:53-108` · hàm · CC 7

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
