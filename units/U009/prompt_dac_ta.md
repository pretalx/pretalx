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
- Mã unit: `U009`
- Tên unit: `SubmitWizard.dispatch`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/views/wizard.py`, dòng `51`–`112` · Độ phức tạp (CC): `25`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  50 |     @transaction.atomic
  51 |     def dispatch(self, request, *args, **kwargs):
  52 |         self.event = self.request.event
  53 |         request.access_code = None
  54 |         if access_code := request.GET.get("access_code"):
  55 |             access_code = request.event.submitter_access_codes.filter(
  56 |                 code__iexact=access_code
  57 |             ).first()
  58 |             if access_code and access_code.is_valid:
  59 |                 request.access_code = access_code
  60 |         if (
  61 |             not request.access_code
  62 |             and not request.event.cfp.is_open_without_access_code
  63 |         ):
  64 |             messages.error(request, _("Proposals are closed"))
  65 |             return redirect(
  66 |                 reverse("cfp:event.start", kwargs={"event": request.event.slug})
  67 |             )
  68 |         if limit_message := submission_limit_message(request.event, request.user):
  69 |             messages.error(request, limit_message)
  70 |             return redirect(request.event.urls.user_submissions)
  71 |         step = None
  72 |         for step in request.event.cfp_flow.steps:
  73 |             if not step.is_applicable(request):
  74 |                 continue
  75 |             if step.identifier == kwargs["step"]:
  76 |                 break
  77 |             step.is_before = True
  78 |             step.resolved_url = step.get_step_url(request)
  79 |         if getattr(step, "is_before", False):  # The current step URL is incorrect
  80 |             raise Http404
  81 |         handler = getattr(step, request.method.lower(), self.http_method_not_allowed)
  82 |         result = handler(request)
  83 | 
  84 |         if request.method == "POST" and (
  85 |             request.POST.get("action", "submit") == "draft"
  86 |             or (step.identifier == "user" and request.GET.get("draft") == "1")
  87 |         ):
  88 |             # Check if the current step is valid before saving as draft
  89 |             # If the form is invalid, the handler already displayed errors and returned
  90 |             # the form page, so we should return that result instead of trying to save
  91 |             step.request = request
  92 |             if not step.is_completed(request):
  93 |                 # Form is invalid, return the error page that was already rendered by the handler
  94 |                 return result
  95 |             return self.done(
  96 |                 request,
  97 |                 draft=True,
  98 |                 steps=[
  99 |                     step
 100 |                     for step in request.event.cfp_flow.steps
 101 |                     if getattr(step, "is_before", False)
 102 |                     or step.identifier == kwargs["step"]
 103 |                     or step.identifier == "user"
 104 |                 ],
 105 |             )
 106 |         if request.method == "GET" or (
 107 |             step.get_next_applicable(request) or not step.is_completed(request)
 108 |         ):
 109 |             if result and (csp_change := step.get_csp_update(request)):
 110 |                 result._csp_update = csp_change  # noqa: SLF001 -- django-csp convention
 111 |             return result
 112 |         return self.done(request)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def dispatch(self, request, *args, **kwargs)`
- Đường dẫn import: `pretalx.cfp.views.wizard`
- Decorator: `transaction.atomic`
- Thuộc lớp: `SubmitWizard(EventPageMixin, View)`
- Thuộc tính `self` được đọc/gán: `self.done`, `self.event`, `self.http_method_not_allowed`, `self.request`
- Hàm/phương thức được gọi: `_`, `getattr`, `handler`, `messages.error`, `redirect`, `request.GET.get`, `request.POST.get`, `request.event.submitter_access_codes.filter`, `request.event.submitter_access_codes.filter(code__iexact=ac…`, `request.method.lower`, `reverse`, `self.done`, `step.get_csp_update`, `step.get_next_applicable`, `step.get_step_url`, `step.is_applicable`, `step.is_completed`, `submission_limit_message`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.http import Http404`
  - `from django.shortcuts import redirect`
  - `from django.urls import reverse`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.submission.domain.cfp import submission_limit_message`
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

### U009 `SubmitWizard.dispatch`
`cfp/views/wizard.py:51-112` · phương thức · CC 25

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
