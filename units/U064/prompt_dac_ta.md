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
- Mã unit: `U064`
- Tên unit: `QuestionView.form_valid`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/cfp.py`, dòng `415`–`462` · Độ phức tạp (CC): `13`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 415 |     def form_valid(self, form):
 416 |         form.instance.event = self.request.event
 417 |         created = form.instance._state.adding
 418 |         save_options = False
 419 |         if form.cleaned_data.get("variant") in ("choices", "multiple_choice"):
 420 |             changed_options = [
 421 |                 option_form
 422 |                 for option_form in self.formset
 423 |                 if option_form.has_changed()
 424 |                 and (option_form.instance.pk or not option_form["DELETE"].value())
 425 |             ]
 426 |             if form.cleaned_data.get("options") and changed_options:
 427 |                 messages.error(
 428 |                     self.request,
 429 |                     _(
 430 |                         "You cannot change the options and upload an option file at the same time."
 431 |                     ),
 432 |                 )
 433 |                 return self.form_invalid(form)
 434 |             if not form.cleaned_data.get("options"):
 435 |                 if not self.formset.is_valid():
 436 |                     return self.form_invalid(form)
 437 |                 save_options = True
 438 | 
 439 |         old_data = {}
 440 |         if not created:
 441 |             old_obj = self.request.event.questions(manager="all_objects").get(
 442 |                 pk=form.instance.pk
 443 |             )
 444 |             old_data = old_obj.get_instance_data()
 445 | 
 446 |         result = super().form_valid(form, skip_logging=True)
 447 | 
 448 |         if save_options:
 449 |             save_related_formset(self.formset, parent=self.object, fk_field="question")
 450 | 
 451 |         if created:
 452 |             form.instance.log_action(".create", person=self.request.user, orga=True)
 453 |         else:
 454 |             form.instance.log_action(
 455 |                 ".update",
 456 |                 person=self.request.user,
 457 |                 orga=True,
 458 |                 old_data=old_data,
 459 |                 new_data=form.instance.get_instance_data(),
 460 |             )
 461 | 
 462 |         return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def form_valid(self, form)`
- Đường dẫn import: `pretalx.orga.views.cfp`
- Thuộc lớp: `QuestionView(OrderActionMixin, OrgaCRUDView)`
- Thuộc tính `self` được đọc/gán: `self.form_invalid`, `self.formset`, `self.object`, `self.request`
- Hàm/phương thức được gọi: `_`, `form.cleaned_data.get`, `form.instance.get_instance_data`, `form.instance.log_action`, `messages.error`, `old_obj.get_instance_data`, `option_form.has_changed`, `option_form['DELETE'].value`, `save_related_formset`, `self.form_invalid`, `self.formset.is_valid`, `self.request.event.questions`, `self.request.event.questions(manager='all_objects').get`, `super`, `super().form_valid`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.forms import save_related_formset`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U064 `QuestionView.form_valid`
`orga/views/cfp.py:415-462` · phương thức · CC 13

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
