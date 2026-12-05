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
- Mã unit: `U012`
- Tên unit: `bulk_create_drafts`
- Loại: `hàm`
- Vị trí: `src/pretalx/mail/domain/queue.py`, dòng `62`–`151` · Độ phức tạp (CC): `24`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  62 | def bulk_create_drafts(template, recipients, *, progress=None):
  63 |     """Bulk-render the template over recipient data, collapsing
  64 |     identical (speaker, subject, text) tuples and saving unique
  65 |     emails as draft.
  66 | 
  67 |     Returns (saved_mails, render_failures).
  68 |     """
  69 |     event = template.event
  70 | 
  71 |     speaker_ids = {r["speaker_id"] for r in recipients if "speaker_id" in r}
  72 |     speakers_by_id = {
  73 |         s.pk: s
  74 |         for s in SpeakerProfile.objects.filter(
  75 |             pk__in=speaker_ids, event=event
  76 |         ).select_related("user", "event")
  77 |     }
  78 |     user_ids = {r["user_id"] for r in recipients if "speaker_id" not in r}
  79 |     speakers_by_user_id = {
  80 |         s.user_id: s
  81 |         for s in SpeakerProfile.objects.filter(
  82 |             user_id__in=user_ids, event=event
  83 |         ).select_related("user", "event")
  84 |     }
  85 | 
  86 |     sub_ids = {r["submission_id"] for r in recipients if "submission_id" in r}
  87 |     subs_by_id = {
  88 |         s.pk: s
  89 |         for s in Submission.objects.filter(pk__in=sub_ids, event=event).select_related(
  90 |             "track", "submission_type", "event"
  91 |         )
  92 |     }
  93 | 
  94 |     slot_ids = {r["slot_id"] for r in recipients if "slot_id" in r}
  95 |     slots_by_id = {
  96 |         s.pk: s
  97 |         for s in TalkSlot.objects.filter(
  98 |             pk__in=slot_ids, schedule__event=event
  99 |         ).select_related(
 100 |             "submission",
 101 |             "submission__event",
 102 |             "submission__track",
 103 |             "submission__submission_type",
 104 |             "schedule",
 105 |             "room",
 106 |         )
 107 |     }
 108 | 
 109 |     total = len(recipients)
 110 |     render_failures = 0
 111 |     dedup_groups = {}
 112 | 
 113 |     for i, entry in enumerate(recipients):
 114 |         if progress:
 115 |             progress(i + 1, total)
 116 |         if speaker_id := entry.get("speaker_id"):
 117 |             speaker = speakers_by_id.get(speaker_id)
 118 |         else:
 119 |             speaker = speakers_by_user_id.get(entry["user_id"])
 120 |         if speaker is None:
 121 |             continue
 122 | 
 123 |         context = {"user": Recipient(speaker)}
 124 |         if submission_id := entry.get("submission_id"):
 125 |             context["submission"] = subs_by_id.get(submission_id)
 126 |         if slot_id := entry.get("slot_id"):
 127 |             context["slot"] = slots_by_id.get(slot_id)
 128 | 
 129 |         locale = speaker.effective_locale
 130 |         if submission := context.get("submission"):
 131 |             locale = submission.get_email_locale(locale)
 132 | 
 133 |         try:
 134 |             mail = render_template_to_mail(
 135 |                 template, locale=locale, context_kwargs=context
 136 |             )
 137 |         except SendMailException:
 138 |             render_failures += 1
 139 |             continue
 140 | 
 141 |         key = (speaker, mail.subject, mail.text)
 142 |         _, submissions = dedup_groups.setdefault(key, (mail, []))
 143 |         if submission := context.get("submission"):
 144 |             submissions.append(submission)
 145 | 
 146 |     saved_mails = []
 147 |     with transaction.atomic():
 148 |         for (speaker, _, _), (mail, submissions) in dedup_groups.items():
 149 |             if save_draft(mail, to_speakers=[speaker], submissions=submissions):
 150 |                 saved_mails.append(mail)
 151 |     return saved_mails, render_failures
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def bulk_create_drafts(template, recipients, *, progress=None)`
- Đường dẫn import: `pretalx.mail.domain.queue`
- Hàm/phương thức được gọi: `Recipient`, `SpeakerProfile.objects.filter`, `SpeakerProfile.objects.filter(pk__in=speaker_ids, event=eve…`, `SpeakerProfile.objects.filter(user_id__in=user_ids, event=e…`, `Submission.objects.filter`, `Submission.objects.filter(pk__in=sub_ids, event=event).sele…`, `TalkSlot.objects.filter`, `TalkSlot.objects.filter(pk__in=slot_ids, schedule__event=ev…`, `context.get`, `dedup_groups.items`, `dedup_groups.setdefault`, `entry.get`, `enumerate`, `len`, `progress`, `render_template_to_mail`, `save_draft`, `saved_mails.append`, `slots_by_id.get`, `speakers_by_id.get`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db import transaction`
  - `from pretalx.common.exceptions import SendMailException`
  - `from pretalx.mail.domain.recipient import Recipient`
  - `from pretalx.mail.domain.render import render_template_to_mail`
  - `from pretalx.person.models import SpeakerProfile`
  - `from pretalx.schedule.models import TalkSlot`
  - `from pretalx.submission.models import Submission`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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

### U012 `bulk_create_drafts`
`mail/domain/queue.py:62-151` · hàm · CC 24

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
