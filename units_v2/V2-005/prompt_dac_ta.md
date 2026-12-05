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
- Mã unit: `V2-005`
- Tên unit: `activitylog_object_parts`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/log.py`, dòng `504`–`560` · Độ phức tạp (CC): `14`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 504 | def activitylog_object_parts(activitylog: ActivityLog):
 505 |     url = ""
 506 |     text = ""
 507 |     link_text = ""
 508 |     if isinstance(activitylog.content_object, Submission):
 509 |         url = activitylog.content_object.orga_urls.base
 510 |         link_text = escape(activitylog.content_object.title)
 511 |         text = _submission_label_text(activitylog.content_object)
 512 |     elif isinstance(activitylog.content_object, SubmissionComment):
 513 |         url = (
 514 |             activitylog.content_object.submission.orga_urls.comments
 515 |             + f"#comment-{activitylog.content_object.pk}"
 516 |         )
 517 |         link_text = escape(activitylog.content_object.submission.title)
 518 |         text = _submission_label_text(activitylog.content_object.submission)
 519 |     elif isinstance(activitylog.content_object, Review):
 520 |         url = activitylog.content_object.submission.orga_urls.reviews
 521 |         link_text = escape(activitylog.content_object.submission.title)
 522 |         text = _submission_label_text(activitylog.content_object.submission)
 523 |     elif isinstance(activitylog.content_object, Question):
 524 |         url = activitylog.content_object.urls.base
 525 |         link_text = escape(activitylog.content_object.question)
 526 |         text = _("Custom field")
 527 |     elif isinstance(activitylog.content_object, AnswerOption):
 528 |         url = activitylog.content_object.question.urls.base
 529 |         link_text = escape(activitylog.content_object.question.question)
 530 |         text = _("Custom field")
 531 |     elif isinstance(activitylog.content_object, Answer):
 532 |         if activitylog.content_object.submission:
 533 |             url = activitylog.content_object.submission.orga_urls.base
 534 |         else:
 535 |             url = activitylog.content_object.question.urls.base
 536 |         link_text = escape(activitylog.content_object.question.question)
 537 |         text = _("Response to custom field")
 538 |     elif isinstance(activitylog.content_object, CfP):
 539 |         url = activitylog.content_object.urls.text
 540 |         link_text = _("Call for Proposals")
 541 |     elif isinstance(activitylog.content_object, MailTemplate):
 542 |         url = activitylog.content_object.urls.base
 543 |         text = _("Email template")
 544 |         link_text = escape(activitylog.content_object.subject)
 545 |     elif isinstance(activitylog.content_object, QueuedMail):
 546 |         url = activitylog.content_object.urls.base
 547 |         text = _("Email")
 548 |         link_text = escape(activitylog.content_object.subject)
 549 |     elif isinstance(activitylog.content_object, SpeakerProfile):
 550 |         url = activitylog.content_object.orga_urls.base
 551 |         text = _("Speaker")
 552 |         link_text = escape(activitylog.content_object.get_display_name())
 553 |     elif isinstance(activitylog.content_object, Event):
 554 |         url = activitylog.content_object.orga_urls.base
 555 |         text = _("Event")
 556 |         link_text = escape(activitylog.content_object.name)
 557 |     elif url := generic_object_url(activitylog.content_object):
 558 |         link_text = escape(str(activitylog.content_object))
 559 |     link_text = link_text or url
 560 |     return text, url, link_text
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def activitylog_object_parts(activitylog: ActivityLog)`
- Đường dẫn import: `pretalx.common.log`
- Hàm/phương thức được gọi: `_`, `_submission_label_text`, `activitylog.content_object.get_display_name`, `escape`, `generic_object_url`, `isinstance`, `str`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.html import escape`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.models.log import ActivityLog`
  - `from pretalx.event.models.event import Event`
  - `from pretalx.mail.models import MailTemplate`
  - `from pretalx.mail.models import QueuedMail`
  - `from pretalx.person.models import SpeakerProfile`
  - `from pretalx.submission.models import Answer`
  - `from pretalx.submission.models import AnswerOption`
  - `from pretalx.submission.models import CfP`
  - `from pretalx.submission.models import Question`
  - `from pretalx.submission.models import Review`
  - `from pretalx.submission.models import Submission`
  - `from pretalx.submission.models import SubmissionComment`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation)
- Driver gọi trực tiếp: `from pretalx.common.log import activitylog_object_parts; activitylog_object_parts(...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): _submission_label_text, generic_object_url | gọi trên tham số đầu vào (driver truyền đối tượng giả): activitylog.content_object.get_display_name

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

### V2-005 `activitylog_object_parts`
`common/log.py:504-560` · hàm · CC 14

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
