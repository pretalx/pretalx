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
- Mã unit: `U026`
- Tên unit: `InfoStep.done`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/flow/steps.py`, dòng `218`–`287` · Độ phức tạp (CC): `18`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 218 |     def done(self, request, draft=False):
 219 |         self.request = request
 220 |         form = self.get_form(from_storage=True)
 221 |         form.is_valid()
 222 | 
 223 |         if access_code := getattr(request, "access_code", None):
 224 |             # Access code redemption is deferred to ``create_submission`` /
 225 |             # ``submit_draft`` so drafts do not consume codes.
 226 |             form.instance.access_code = access_code
 227 | 
 228 |         if form.instance._state.adding:
 229 |             # New proposal or new draft.
 230 |             form.instance.event = self.event
 231 |             form.instance.state = (
 232 |                 SubmissionStates.DRAFT if draft else SubmissionStates.SUBMITTED
 233 |             )
 234 |             form.save(commit=False)  # Apply default values
 235 |             submission = create_submission(
 236 |                 submission=form.instance,
 237 |                 user=request.user,
 238 |                 speakers=[request.user],
 239 |                 tags=form.cleaned_data.get("tags") or (),
 240 |                 invite_addresses=form.cleaned_data.get("additional_speaker"),
 241 |                 send_initial_mails=not draft,
 242 |             )
 243 |         else:
 244 |             submission = form.save()
 245 |             emails = form.cleaned_data.get("additional_speaker") or []
 246 |             if not draft and submission.state == SubmissionStates.DRAFT:
 247 |                 submit_draft(submission, user=request.user, invite_addresses=emails)
 248 |             else:
 249 |                 apply_invite_addresses(submission, emails, sender=request.user)
 250 | 
 251 |         if self._resources_enabled:
 252 |             formset = self.get_resource_formset(
 253 |                 submission=submission, from_storage=True
 254 |             )
 255 |             if formset and formset.is_valid():
 256 |                 for resource_form in formset.forms:
 257 |                     if resource_form.cleaned_data.get("DELETE"):
 258 |                         if resource_form.instance.pk:
 259 |                             resource_form.instance.delete()
 260 |                     elif resource_form.has_changed():
 261 |                         # Existing resources arrive bound to their pk via the
 262 |                         # hidden id field, so save() updates in place; new
 263 |                         # resources need the submission attached first.
 264 |                         resource = resource_form.save(commit=False)
 265 |                         resource.submission = submission
 266 |                         resource.save()
 267 | 
 268 |         message = _(
 269 |             "Congratulations, you’ve submitted your proposal! You can continue to make changes to it "
 270 |             "up to the submission deadline, and you will be notified of any changes or questions."
 271 |         )
 272 |         if request.user.email_verification_state == EmailVerificationState.UNVERIFIED:
 273 |             if draft:
 274 |                 message = _(
 275 |                     "Your draft has been saved. Confirm your email address to continue."
 276 |                 )
 277 |             else:
 278 |                 message = _(
 279 |                     "Congratulations, you’ve submitted your proposal! Confirm your email address to continue."
 280 |                 )
 281 |         elif draft:
 282 |             message = _(
 283 |                 "Your draft was saved. You can continue to edit it as long as the CfP is open."
 284 |             )
 285 |         messages.success(self.request, message)
 286 | 
 287 |         request.submission = submission
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def done(self, request, draft=False)`
- Đường dẫn import: `pretalx.cfp.flow.steps`
- Thuộc lớp: `InfoStep(DedraftMixin, FormFlowStep)`
- Thuộc tính `self` được đọc/gán: `self._resources_enabled`, `self.event`, `self.get_form`, `self.get_resource_formset`, `self.request`
- Hàm/phương thức được gọi: `_`, `apply_invite_addresses`, `create_submission`, `form.cleaned_data.get`, `form.is_valid`, `form.save`, `formset.is_valid`, `getattr`, `messages.success`, `resource.save`, `resource_form.cleaned_data.get`, `resource_form.has_changed`, `resource_form.instance.delete`, `resource_form.save`, `self.get_form`, `self.get_resource_formset`, `submit_draft`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.person.enums import EmailVerificationState`
  - `from pretalx.submission.domain.submission import apply_invite_addresses`
  - `from pretalx.submission.domain.submission import create_submission`
  - `from pretalx.submission.domain.submission import submit_draft`
  - `from pretalx.submission.models import SubmissionStates`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U026 `InfoStep.done`
`cfp/flow/steps.py:218-287` · phương thức · CC 18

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
