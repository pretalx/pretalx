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
- Mã unit: `V2-016`
- Tên unit: `ProfileView.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/views/user.py`, dòng `141`–`199` · Độ phức tạp (CC): `9`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 140 |     @transaction.atomic
 141 |     def post(self, request, *args, **kwargs):
 142 |         if request.POST.get("form") == "cancel_email_change":
 143 |             cancel_email_change(request.user)
 144 |             messages.success(request, phrases.base.email_change_cancelled)
 145 |             return redirect("cfp:event.user.view", event=self.request.event.slug)
 146 |         if self.login_form.is_bound and self.login_form.is_valid():
 147 |             speaker = self.request.user.get_speaker(self.request.event)
 148 |             old_data = (
 149 |                 SpeakerProfile.objects.with_user_data()
 150 |                 .get(pk=speaker.pk)
 151 |                 .get_instance_data()
 152 |             )
 153 |             self.login_form.save()
 154 |             if self.login_form.email_change_requested:
 155 |                 messages.info(
 156 |                     request,
 157 |                     phrases.base.email_confirmation_sent
 158 |                     % {"email": self.login_form.cleaned_data["email"]},
 159 |                 )
 160 |             if "contact_email" in self.login_form.changed_data:
 161 |                 speaker.log_action(
 162 |                     "pretalx.user.profile.update",
 163 |                     person=request.user,
 164 |                     old_data=old_data,
 165 |                     new_data=speaker.get_instance_data(),
 166 |                 )
 167 |         elif self.profile_form.is_bound and self.profile_form.is_valid():
 168 |             speaker = self.request.user.get_speaker(self.request.event)
 169 |             old_data = (
 170 |                 SpeakerProfile.objects.with_user_data()
 171 |                 .get(pk=speaker.pk)
 172 |                 .get_instance_data()
 173 |             )
 174 |             self.profile_form.save()
 175 |             if self.profile_form.has_changed():
 176 |                 new_data = self.profile_form.instance.get_instance_data()
 177 |                 speaker.log_action(
 178 |                     "pretalx.user.profile.update",
 179 |                     person=request.user,
 180 |                     old_data=old_data,
 181 |                     new_data=new_data,
 182 |                 )
 183 |         elif self.questions_form.is_bound and self.questions_form.is_valid():
 184 |             speaker = self.request.user.get_speaker(self.request.event)
 185 |             old_questions_data = self.questions_form.serialize_answers()
 186 |             self.questions_form.save()
 187 |             if self.questions_form.has_changed():
 188 |                 new_questions_data = self.questions_form.serialize_answers()
 189 |                 speaker.log_action(
 190 |                     "pretalx.user.profile.update",
 191 |                     person=request.user,
 192 |                     old_data=old_questions_data,
 193 |                     new_data=new_questions_data,
 194 |                 )
 195 |         else:
 196 |             return super().get(request, *args, **kwargs)
 197 | 
 198 |         messages.success(self.request, phrases.base.saved)
 199 |         return redirect("cfp:event.user.view", event=self.request.event.slug)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def post(self, request, *args, **kwargs)`
- Đường dẫn import: `pretalx.cfp.views.user`
- Decorator: `transaction.atomic`
- Thuộc lớp: `ProfileView(LoggedInEventPageMixin, TemplateView)`
- Thuộc tính `self` được đọc/gán: `self.login_form`, `self.profile_form`, `self.questions_form`, `self.request`
- Hàm/phương thức được gọi: `SpeakerProfile.objects.with_user_data`, `SpeakerProfile.objects.with_user_data().get`, `SpeakerProfile.objects.with_user_data().get(pk=speaker.pk).…`, `cancel_email_change`, `messages.info`, `messages.success`, `redirect`, `request.POST.get`, `self.login_form.is_valid`, `self.login_form.save`, `self.profile_form.has_changed`, `self.profile_form.instance.get_instance_data`, `self.profile_form.is_valid`, `self.profile_form.save`, `self.questions_form.has_changed`, `self.questions_form.is_valid`, `self.questions_form.save`, `self.questions_form.serialize_answers`, `self.request.user.get_speaker`, `speaker.get_instance_data`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.shortcuts import redirect`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.person.domain.verification import cancel_email_change`
  - `from pretalx.person.models import SpeakerProfile`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.cfp.views.user import ProfileView; ProfileView.post(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `6` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): cancel_email_change | truy cập CSDL qua ORM/transaction (thay bằng stub): SpeakerProfile.objects.with_user_data().get(pk=speaker.pk).…, SpeakerProfile.objects.with_user_data().get, SpeakerProfile.objects.with_user_data, @transaction.atomic | phương thức lớp cha qua super() (thay bằng stub): super().get | phương thức/thuộc tính của self/cls (đối tượng giả): self.login_form.is_valid, self.request.user.get_speaker, self.login_form.save, self.profile_form.is_valid, self.profile_form.save, self.profile_form.has_changed, … (+5) | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.POST.get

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

### V2-016 `ProfileView.post`
`cfp/views/user.py:141-199` · phương thức · CC 9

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
