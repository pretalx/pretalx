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
- Mã unit: `U054`
- Tên unit: `UserSettings.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/person.py`, dòng `81`–`128` · Độ phức tạp (CC): `14`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  80 |     @transaction.atomic
  81 |     def post(self, request, *args, **kwargs):
  82 |         if request.POST.get("form") == "cancel_email_change":
  83 |             cancel_email_change(request.user)
  84 |             messages.success(request, phrases.base.email_change_cancelled)
  85 |         elif self.login_form.is_bound and self.login_form.is_valid():
  86 |             self.login_form.save()
  87 |             messages.success(request, phrases.base.saved)
  88 |             if self.login_form.email_change_requested:
  89 |                 messages.info(
  90 |                     request,
  91 |                     phrases.base.email_confirmation_sent
  92 |                     % {"email": self.login_form.cleaned_data["email"]},
  93 |                 )
  94 |         elif self.profile_form.is_bound and self.profile_form.is_valid():
  95 |             self.profile_form.save()
  96 |             messages.success(request, phrases.base.saved)
  97 |             request.user.log_action("pretalx.user.profile.update")
  98 |         elif (
  99 |             self.token_form.is_bound
 100 |             and is_any_organiser(request.user, None)
 101 |             and self.token_form.is_valid()
 102 |         ):
 103 |             token = self.token_form.save()
 104 |             messages.info(
 105 |                 request,
 106 |                 _(
 107 |                     "This is your new API token. Please make sure to save it, as it will not be shown again:"
 108 |                 )
 109 |                 + f" {token.token}",
 110 |             )
 111 |             token.log_action(
 112 |                 "pretalx.user.token.create", person=request.user, data=token.serialize()
 113 |             )
 114 |         elif token_id := request.POST.get("tokenupgrade"):
 115 |             token = request.user.api_tokens.filter(pk=token_id).first()
 116 |             if token:
 117 |                 upgrade_token(token)
 118 |                 messages.success(request, _("The API token has been upgraded."))
 119 |         elif token_id := request.POST.get("revoke"):
 120 |             with scopes_disabled():
 121 |                 token = request.user.api_tokens.filter(pk=token_id).first()
 122 |             if token:
 123 |                 revoke_token(token)
 124 |                 messages.success(request, _("The API token was revoked."))
 125 |         else:
 126 |             messages.error(self.request, phrases.base.error_saving_changes)
 127 |             return self.get(request, *args, **kwargs)
 128 |         return redirect(self.get_success_url())
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def post(self, request, *args, **kwargs)`
- Đường dẫn import: `pretalx.orga.views.person`
- Decorator: `transaction.atomic`
- Thuộc lớp: `UserSettings(TemplateView)`
- Thuộc tính `self` được đọc/gán: `self.get`, `self.get_success_url`, `self.login_form`, `self.profile_form`, `self.request`, `self.token_form`
- Hàm/phương thức được gọi: `_`, `cancel_email_change`, `is_any_organiser`, `messages.error`, `messages.info`, `messages.success`, `redirect`, `request.POST.get`, `request.user.api_tokens.filter`, `request.user.api_tokens.filter(pk=token_id).first`, `request.user.log_action`, `revoke_token`, `scopes_disabled`, `self.get`, `self.get_success_url`, `self.login_form.is_valid`, `self.login_form.save`, `self.profile_form.is_valid`, `self.profile_form.save`, `self.token_form.is_valid`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.shortcuts import redirect`
  - `from django.utils.translation import gettext_lazy as _`
  - `from django_scopes import scopes_disabled`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.event.rules import is_any_organiser`
  - `from pretalx.person.domain.auth_token import revoke_token`
  - `from pretalx.person.domain.auth_token import upgrade_token`
  - `from pretalx.person.domain.verification import cancel_email_change`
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

### U054 `UserSettings.post`
`orga/views/person.py:81-128` · phương thức · CC 14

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
