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
- Mã unit: `V2-038`
- Tên unit: `SubmissionStateChange.form_valid`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/submission.py`, dòng `254`–`305` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 253 |     @transaction.atomic
 254 |     def form_valid(self, form):
 255 |         pending = form.cleaned_data.get("pending")
 256 |         if self._target == self.object.state:
 257 |             if pending:
 258 |                 messages.info(
 259 |                     self.request,
 260 |                     _(
 261 |                         "This proposal is already in the selected state, so it cannot also be set as its pending state."
 262 |                     ),
 263 |                 )
 264 |                 return redirect(self.get_success_url())
 265 |             if not self.object.pending_state:
 266 |                 return redirect(self.get_success_url())
 267 | 
 268 |         current = self.object.state
 269 |         try:
 270 |             self.do(pending=pending)
 271 |         except SubmissionError as e:
 272 |             messages.error(self.request, str(e))
 273 |             return redirect(self.get_success_url())
 274 | 
 275 |         if pending:
 276 |             return redirect(self.get_success_url())
 277 | 
 278 |         check_mail_template = {
 279 |             (
 280 |                 SubmissionStates.ACCEPTED,
 281 |                 SubmissionStates.REJECTED,
 282 |             ): mail_template_by_role(
 283 |                 self.request.event, MailTemplateRoles.SUBMISSION_ACCEPT
 284 |             ),
 285 |             (
 286 |                 SubmissionStates.REJECTED,
 287 |                 SubmissionStates.ACCEPTED,
 288 |             ): mail_template_by_role(
 289 |                 self.request.event, MailTemplateRoles.SUBMISSION_REJECT
 290 |             ),
 291 |         }
 292 |         if template := check_mail_template.get((current, self.object.state)):
 293 |             pending_emails = self.request.event.queued_mails.filter(
 294 |                 template=template,
 295 |                 state=QueuedMailStates.DRAFT,
 296 |                 to_speakers__in=self.object.speakers.all(),
 297 |             )
 298 |             if pending_emails.exists():
 299 |                 messages.warning(
 300 |                     self.request,
 301 |                     _(
 302 |                         "There may be pending emails for this proposal that are now incorrect or outdated."
 303 |                     ),
 304 |                 )
 305 |         return redirect(self.get_success_url())
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def form_valid(self, form)`
- Đường dẫn import: `pretalx.orga.views.submission`
- Decorator: `transaction.atomic`
- Thuộc lớp: `SubmissionStateChange(SubmissionViewMixin, ConfirmDialogMixin, FormView)`
- Thuộc tính `self` được đọc/gán: `self._target`, `self.do`, `self.get_success_url`, `self.object`, `self.request`
- Hàm/phương thức được gọi: `_`, `check_mail_template.get`, `form.cleaned_data.get`, `mail_template_by_role`, `messages.error`, `messages.info`, `messages.warning`, `pending_emails.exists`, `redirect`, `self.do`, `self.get_success_url`, `self.object.speakers.all`, `self.request.event.queued_mails.filter`, `str`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.shortcuts import redirect`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.exceptions import SubmissionError`
  - `from pretalx.mail.domain.template import mail_template_by_role`
  - `from pretalx.mail.enums import MailTemplateRoles`
  - `from pretalx.mail.enums import QueuedMailStates`
  - `from pretalx.submission.models import SubmissionStates`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.views.submission import SubmissionStateChange; SubmissionStateChange.form_valid(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): mail_template_by_role | truy cập CSDL qua ORM/transaction (thay bằng stub): @transaction.atomic | phương thức/thuộc tính của self/cls (đối tượng giả): self.do, self.request.event.queued_mails.filter, self.get_success_url, self.object.speakers.all | gọi trên tham số đầu vào (driver truyền đối tượng giả): form.cleaned_data.get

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

### V2-038 `SubmissionStateChange.form_valid`
`orga/views/submission.py:254-305` · phương thức · CC 7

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
