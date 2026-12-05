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
- Mã unit: `V2-026`
- Tên unit: `BulkTagging.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/review.py`, dòng `409`–`450` · Độ phức tạp (CC): `8`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 408 |     @transaction.atomic
 409 |     def post(self, request, *args, **kwargs):
 410 |         if not self.tag_form.is_valid():
 411 |             messages.error(request, phrases.base.error_saving_changes)
 412 |             return self.get(request, *args, **kwargs)
 413 | 
 414 |         tags = self.tag_form.cleaned_data["tags"]
 415 |         action = self.tag_form.cleaned_data["action"]
 416 |         submission_codes = [
 417 |             key.removeprefix("s-")
 418 |             for key, value in request.POST.items()
 419 |             if key.startswith("s-") and value == "on"
 420 |         ]
 421 | 
 422 |         if not submission_codes:
 423 |             messages.warning(request, _("No proposals were selected."))
 424 |             return self.get(request, *args, **kwargs)
 425 | 
 426 |         submissions = self.submissions.filter(code__in=submission_codes)
 427 |         count = 0
 428 |         for submission in submissions:
 429 |             if action == "add":
 430 |                 submission.tags.add(*tags)
 431 |             else:
 432 |                 submission.tags.remove(*tags)
 433 |             count += 1
 434 | 
 435 |         if count:
 436 |             if action == "add":
 437 |                 messages.success(
 438 |                     request, _("Added tags to {count} proposals.").format(count=count)
 439 |                 )
 440 |             else:
 441 |                 messages.success(
 442 |                     request,
 443 |                     _("Removed tags from {count} proposals.").format(count=count),
 444 |                 )
 445 | 
 446 |         # Redirect to next_url if available, otherwise stay on page
 447 |         next_url = get_next_url(request)
 448 |         if next_url:
 449 |             return redirect(next_url)
 450 |         return self.get(request, *args, **kwargs)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def post(self, request, *args, **kwargs)`
- Đường dẫn import: `pretalx.orga.views.review`
- Decorator: `transaction.atomic`
- Thuộc lớp: `BulkTagging(EventPermissionRequired, SubmissionListMixin, TemplateView)`
- Thuộc tính `self` được đọc/gán: `self.get`, `self.submissions`, `self.tag_form`
- Hàm/phương thức được gọi: `_`, `_('Added tags to {count} proposals.').format`, `_('Removed tags from {count} proposals.').format`, `get_next_url`, `key.removeprefix`, `key.startswith`, `messages.error`, `messages.success`, `messages.warning`, `redirect`, `request.POST.items`, `self.get`, `self.submissions.filter`, `self.tag_form.is_valid`, `submission.tags.add`, `submission.tags.remove`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.shortcuts import redirect`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.common.views.redirect import get_next_url`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.views.review import BulkTagging; BulkTagging.post(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): get_next_url | truy cập CSDL qua ORM/transaction (thay bằng stub): @transaction.atomic | phương thức/thuộc tính của self/cls (đối tượng giả): self.submissions.filter, self.get, self.tag_form.is_valid | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.POST.items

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

### V2-026 `BulkTagging.post`
`orga/views/review.py:409-450` · phương thức · CC 8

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
