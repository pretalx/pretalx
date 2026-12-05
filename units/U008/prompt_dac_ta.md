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
- Mã unit: `U008`
- Tên unit: `SubmissionContent.form_valid`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/submission.py`, dòng `675`–`746` · Độ phức tạp (CC): `26`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 674 |     @transaction.atomic()
 675 |     def form_valid(self, form):
 676 |         created = form.instance._state.adding
 677 |         speaker_form = self.new_speaker_form
 678 |         if speaker_form and not speaker_form.is_valid():
 679 |             return self.form_invalid(form)
 680 |         if not self._questions_form.is_valid():
 681 |             messages.error(self.request, phrases.base.error_saving_changes)
 682 |             return self.get(self.request, *self.args, **self.kwargs)
 683 |         if not created and self._formset and not self._formset.is_valid():
 684 |             messages.error(self.request, phrases.base.error_saving_changes)
 685 |             return self.get(self.request, *self.args, **self.kwargs)
 686 |         self.object = form.instance
 687 | 
 688 |         old_submission_data = {}
 689 |         old_questions_data = {}
 690 |         if not created:
 691 |             old_submission = Submission.objects.get(pk=form.instance.pk)
 692 |             old_submission_data = old_submission.get_instance_data() or {}
 693 |             old_questions_data = self._questions_form.serialize_answers() or {}
 694 | 
 695 |         form.instance.event = self.request.event
 696 | 
 697 |         if created:
 698 |             try:
 699 |                 create_submission(
 700 |                     submission=form.instance,
 701 |                     user=self.request.user,
 702 |                     orga=True,
 703 |                     tags=form.cleaned_data.get("tags"),
 704 |                 )
 705 |             except SubmissionError as e:
 706 |                 messages.error(self.request, str(e))
 707 |                 self.object = None
 708 |                 return self.form_invalid(form)
 709 |             self.object = form.instance
 710 |             result = redirect(self.get_success_url())
 711 |         else:
 712 |             result = super().form_valid(form, skip_logging=True)
 713 |             self.object = form.instance
 714 |         if (scheduling := form.scheduling_kwargs()) is not None:
 715 |             set_wip_slot(self.object, **scheduling)
 716 |         self._questions_form.save(submission=form.instance)
 717 | 
 718 |         if created:
 719 |             if speaker_form and speaker_form.has_speaker_data:
 720 |                 try:
 721 |                     speaker_form.add_speaker_to(form.instance, user=self.request.user)
 722 |                 except SendMailException as exception:
 723 |                     messages.error(self.request, str(exception))
 724 |         elif self._formset:
 725 |             save_related_formset(
 726 |                 self._formset, parent=form.instance, fk_field="submission"
 727 |             )
 728 | 
 729 |         if message := self.messages.get(self.permission_action):
 730 |             messages.success(self.request, message)
 731 | 
 732 |         if not created and (
 733 |             form.has_changed()
 734 |             or self._questions_form.has_changed()
 735 |             or (self._formset and self._formset.has_changed())
 736 |         ):
 737 |             new_submission_data = form.instance.get_instance_data() or {}
 738 |             new_questions_data = self._questions_form.serialize_answers() or {}
 739 |             form.instance.log_action(
 740 |                 ".update",
 741 |                 person=self.request.user,
 742 |                 orga=True,
 743 |                 old_data=json_roundtrip(old_submission_data | old_questions_data),
 744 |                 new_data=json_roundtrip(new_submission_data | new_questions_data),
 745 |             )
 746 |         return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def form_valid(self, form)`
- Đường dẫn import: `pretalx.orga.views.submission`
- Decorator: `transaction.atomic()`
- Thuộc lớp: `SubmissionContent(ReviewerSubmissionFilter, SubmissionViewMixin, CreateOrUpdateView)`
- Thuộc tính `self` được đọc/gán: `self._formset`, `self._questions_form`, `self.args`, `self.form_invalid`, `self.get`, `self.get_success_url`, `self.kwargs`, `self.messages`, `self.new_speaker_form`, `self.object`, `self.permission_action`, `self.request`
- Hàm/phương thức được gọi: `Submission.objects.get`, `create_submission`, `form.cleaned_data.get`, `form.has_changed`, `form.instance.get_instance_data`, `form.instance.log_action`, `form.scheduling_kwargs`, `json_roundtrip`, `messages.error`, `messages.success`, `old_submission.get_instance_data`, `redirect`, `save_related_formset`, `self._formset.has_changed`, `self._formset.is_valid`, `self._questions_form.has_changed`, `self._questions_form.is_valid`, `self._questions_form.save`, `self._questions_form.serialize_answers`, `self.form_invalid`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
  - `from django.db import transaction`
  - `from django.shortcuts import redirect`
  - `from pretalx.common.exceptions import SendMailException`
  - `from pretalx.common.exceptions import SubmissionError`
  - `from pretalx.common.forms import save_related_formset`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.common.text.serialize import json_roundtrip`
  - `from pretalx.submission.domain.submission import create_submission`
  - `from pretalx.submission.domain.submission import set_wip_slot`
  - `from pretalx.submission.models import Submission`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U008 `SubmissionContent.form_valid`
`orga/views/submission.py:675-746` · phương thức · CC 26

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
