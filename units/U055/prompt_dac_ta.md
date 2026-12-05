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
- Mã unit: `U055`
- Tên unit: `ReviewDashboard.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/review.py`, dòng `143`–`212` · Độ phức tạp (CC): `14`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 142 |     @transaction.atomic
 143 |     def post(self, request, *args, **kwargs):
 144 |         total = {"accept": 0, "reject": 0, "error": 0}
 145 |         pending = self.get_pending(request)
 146 |         unmailed_speakers = {}
 147 |         target_states = {
 148 |             "accept": SubmissionStates.ACCEPTED,
 149 |             "reject": SubmissionStates.REJECTED,
 150 |         }
 151 |         for key, value in request.POST.items():
 152 |             if not key.startswith("s-") or value not in target_states:
 153 |                 continue
 154 |             code = key.removeprefix("s-")
 155 |             try:
 156 |                 submission = (
 157 |                     request.event.submissions.filter(state=SubmissionStates.SUBMITTED)
 158 |                     .with_display_data()
 159 |                     .with_sorted_speakers()
 160 |                     .get(code=code)
 161 |                 )
 162 |             except (Submission.DoesNotExist, ValueError):
 163 |                 total["error"] += 1
 164 |                 continue
 165 |             if not request.user.has_perm(
 166 |                 "submission.accept_or_reject_submission", submission
 167 |             ):
 168 |                 total["error"] += 1
 169 |                 continue
 170 |             if pending:
 171 |                 set_pending_state(submission, target_states[value])
 172 |             else:
 173 |                 set_submission_state(
 174 |                     submission, target_states[value], person=request.user, orga=True
 175 |                 )
 176 |                 for speaker in submission.speakers.all():
 177 |                     if not speaker.user_id:
 178 |                         unmailed_speakers.setdefault(speaker.pk, speaker)
 179 |             total[value] += 1
 180 |         if unmailed_speakers:
 181 |             messages.warning(
 182 |                 request,
 183 |                 str(
 184 |                     _(
 185 |                         "The following speakers have no account and were not emailed automatically: {names}"
 186 |                     )
 187 |                 ).format(
 188 |                     names=", ".join(
 189 |                         speaker.get_display_name()
 190 |                         for speaker in unmailed_speakers.values()
 191 |                     )
 192 |                 ),
 193 |             )
 194 |         if total["accept"] or total["reject"]:
 195 |             msg = str(
 196 |                 _(
 197 |                     "Success! {accepted} proposals were accepted, {rejected} proposals were rejected."
 198 |                 )
 199 |             ).format(accepted=total["accept"], rejected=total["reject"])
 200 |             if total["error"]:
 201 |                 msg += " " + str(
 202 |                     _("We were unable to change the state of {count} proposals.")
 203 |                 ).format(count=total["error"])
 204 |             messages.success(request, msg)
 205 |         else:
 206 |             messages.error(
 207 |                 request,
 208 |                 str(
 209 |                     _("We were unable to change the state of all {count} proposals.")
 210 |                 ).format(count=total["error"]),
 211 |             )
 212 |         return super().get(request, *args, **kwargs)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def post(self, request, *args, **kwargs)`
- Đường dẫn import: `pretalx.orga.views.review`
- Decorator: `transaction.atomic`
- Thuộc lớp: `ReviewDashboard(EventPermissionRequired, SubmissionListMixin, OrgaTableMixin, ListView)`
- Thuộc tính `self` được đọc/gán: `self.get_pending`
- Hàm/phương thức được gọi: `', '.join`, `_`, `key.removeprefix`, `key.startswith`, `messages.error`, `messages.success`, `messages.warning`, `request.POST.items`, `request.event.submissions.filter`, `request.event.submissions.filter(state=SubmissionStates.SUB…`, `request.user.has_perm`, `self.get_pending`, `set_pending_state`, `set_submission_state`, `speaker.get_display_name`, `str`, `str(_('Success! {accepted} proposals were accepted, {reject…`, `str(_('The following speakers have no account and were not …`, `str(_('We were unable to change the state of all {count} pr…`, `str(_('We were unable to change the state of {count} propos…`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.submission.domain.submission import set_pending_state`
  - `from pretalx.submission.domain.submission import set_submission_state`
  - `from pretalx.submission.models import Submission`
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

### U055 `ReviewDashboard.post`
`orga/views/review.py:143-212` · phương thức · CC 14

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
