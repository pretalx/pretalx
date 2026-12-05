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
- Mã unit: `V2-037`
- Tên unit: `BulkReview.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/review.py`, dòng `342`–`375` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 341 |     @transaction.atomic
 342 |     def post(self, request, *args, **kwargs):
 343 |         submission_code = request.POST.get("_submission", "")
 344 |         submission = self.submissions.filter(code=submission_code).first()
 345 |         if not submission:
 346 |             if is_htmx(request):
 347 |                 return HttpResponse(status=404)
 348 |             messages.error(request, phrases.base.error_saving_changes)
 349 |             return redirect(request.path)
 350 | 
 351 |         instance = (
 352 |             request.event.reviews.filter(user=request.user, submission=submission)
 353 |             .prefetch_related("scores", "scores__category")
 354 |             .first()
 355 |         )
 356 |         form = self._build_form(submission, instance=instance, bind_data=True)
 357 | 
 358 |         if form.is_valid():
 359 |             if form.has_changed():
 360 |                 form.save()
 361 |             if not is_htmx(request):
 362 |                 messages.success(request, phrases.base.saved)
 363 |                 return redirect(request.path)
 364 |             row = self._build_row(submission, form, state="saved")
 365 |         else:
 366 |             if not is_htmx(request):
 367 |                 messages.error(request, phrases.base.error_saving_changes)
 368 |                 return redirect(request.path)
 369 |             row = self._build_row(submission, form, state="error")
 370 | 
 371 |         return render(
 372 |             request,
 373 |             "orga/review/bulk.html#bulk-review-row",
 374 |             {"row": row, "can_view_speakers": self.can_view_speakers},
 375 |         )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def post(self, request, *args, **kwargs)`
- Đường dẫn import: `pretalx.orga.views.review`
- Decorator: `transaction.atomic`
- Thuộc lớp: `BulkReview(EventPermissionRequired, Filterable, TemplateView)`
- Thuộc tính `self` được đọc/gán: `self._build_form`, `self._build_row`, `self.can_view_speakers`, `self.submissions`
- Hàm/phương thức được gọi: `HttpResponse`, `form.has_changed`, `form.is_valid`, `form.save`, `is_htmx`, `messages.error`, `messages.success`, `redirect`, `render`, `request.POST.get`, `request.event.reviews.filter`, `request.event.reviews.filter(user=request.user, submission=…`, `self._build_form`, `self._build_row`, `self.submissions.filter`, `self.submissions.filter(code=submission_code).first`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.http import HttpResponse`
  - `from django.shortcuts import redirect`
  - `from django.shortcuts import render`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.common.views.helpers import is_htmx`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.views.review import BulkReview; BulkReview.post(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): is_htmx | truy cập CSDL qua ORM/transaction (thay bằng stub): @transaction.atomic | phương thức/thuộc tính của self/cls (đối tượng giả): self.submissions.filter(code=submission_code).first, self._build_form, self._build_row, self.submissions.filter | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.POST.get, request.event.reviews.filter(user=request.user, submission=…, request.event.reviews.filter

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

### V2-037 `BulkReview.post`
`orga/views/review.py:342-375` · phương thức · CC 7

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
