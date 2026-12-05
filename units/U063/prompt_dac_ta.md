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
- Mã unit: `U063`
- Tên unit: `AsyncFileDownloadMixin._check_task_status`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/views/mixins.py`, dòng `587`–`630` · Độ phức tạp (CC): `13`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 587 |     def _check_task_status(self, request, async_id):
 588 |         result = self._get_async_result(async_id)
 589 |         is_ready = result.ready()
 590 |         is_successful = result.successful() if is_ready else False
 591 | 
 592 |         cached_file = None
 593 |         if is_ready and is_successful:
 594 |             if result.result:
 595 |                 try:
 596 |                     cached_file = CachedFile.objects.filter(id=result.result).first()
 597 |                 except (ValueError, ValidationError):
 598 |                     cached_file = None
 599 |             is_successful = (
 600 |                 cached_file is not None
 601 |                 and bool(cached_file.file)
 602 |                 and cached_file.allowed_for_session(request, self.async_download_salt)
 603 |             )
 604 | 
 605 |         context = {"async_id": async_id, **self.get_async_download_context()}
 606 | 
 607 |         if request.headers.get("HX-Request"):
 608 |             if is_ready:
 609 |                 if is_successful:
 610 |                     context["download_url"] = (
 611 |                         f"{request.path}?cached_file={result.result}"
 612 |                     )
 613 |                     return render(
 614 |                         request, "orga/includes/async_download.html#success", context
 615 |                     )
 616 |                 context["back_url"] = self.get_error_redirect_url()
 617 |                 return render(
 618 |                     request, "orga/includes/async_download.html#error", context
 619 |                 )
 620 |             return render(
 621 |                 request, "orga/includes/async_download.html#waiting-spinner", context
 622 |             )
 623 | 
 624 |         if is_ready:
 625 |             if is_successful:
 626 |                 return self._serve_cached_file(request, cached_file)
 627 |             messages.error(request, _("Export failed. Please try again."))
 628 |             return redirect(self.get_error_redirect_url())
 629 | 
 630 |         return render(request, self.get_async_waiting_template(), context)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _check_task_status(self, request, async_id)`
- Đường dẫn import: `pretalx.common.views.mixins`
- Thuộc lớp: `AsyncFileDownloadMixin(object)`
- Thuộc tính `self` được đọc/gán: `self._get_async_result`, `self._serve_cached_file`, `self.async_download_salt`, `self.get_async_download_context`, `self.get_async_waiting_template`, `self.get_error_redirect_url`
- Hàm/phương thức được gọi: `CachedFile.objects.filter`, `CachedFile.objects.filter(id=result.result).first`, `_`, `bool`, `cached_file.allowed_for_session`, `messages.error`, `redirect`, `render`, `request.headers.get`, `result.ready`, `result.successful`, `self._get_async_result`, `self._serve_cached_file`, `self.get_async_download_context`, `self.get_async_waiting_template`, `self.get_error_redirect_url`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.core.exceptions import ValidationError`
  - `from django.shortcuts import redirect`
  - `from django.shortcuts import render`
  - `from django.utils.translation import gettext_lazy as _`
  - `from django_context_decorator import context`
  - `from pretalx.common.models.file import CachedFile`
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

### U063 `AsyncFileDownloadMixin._check_task_status`
`common/views/mixins.py:587-630` · phương thức · CC 13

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
