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
- Mã unit: `U067`
- Tên unit: `SubmissionOrgaForm._configure_attendee_signup_required`
- Loại: `phương thức`
- Vị trí: `src/pretalx/submission/interfaces/forms/submission.py`, dòng `419`–`454` · Độ phức tạp (CC): `13`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 419 |     def _configure_attendee_signup_required(self):
 420 |         if not self.event.get_feature_flag("attendee_signup"):
 421 |             self.fields.pop("attendee_signup_required", None)
 422 |             return
 423 |         field = self.fields.get("attendee_signup_required")
 424 |         if not field:
 425 |             return
 426 |         required_label = _("Requires signup")
 427 |         not_required_label = _("No signup")
 428 |         track = self.instance.track if self.instance.track_id else None
 429 |         submission_type = (
 430 |             self.instance.submission_type if self.instance.submission_type_id else None
 431 |         )
 432 |         inherited_default = bool(track and track.attendee_signup_required) or bool(
 433 |             submission_type and submission_type.attendee_signup_required
 434 |         )
 435 |         empty_label = _("Default (currently: {value})").format(
 436 |             value=required_label if inherited_default else not_required_label
 437 |         )
 438 |         field.choices = [
 439 |             ("unknown", empty_label),
 440 |             ("true", required_label),
 441 |             ("false", not_required_label),
 442 |         ]
 443 |         if (
 444 |             not self.instance._state.adding
 445 |             and self.instance.attendee_signup_required is True
 446 |         ):
 447 |             self.initial["attendee_signup_required"] = "true"
 448 |         elif (
 449 |             not self.instance._state.adding
 450 |             and self.instance.attendee_signup_required is False
 451 |         ):
 452 |             self.initial["attendee_signup_required"] = "false"
 453 |         else:
 454 |             self.initial["attendee_signup_required"] = "unknown"
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _configure_attendee_signup_required(self)`
- Đường dẫn import: `pretalx.submission.interfaces.forms.submission`
- Thuộc lớp: `SubmissionOrgaForm(ReadOnlyFlag, RequestRequire, forms.ModelForm)`
- Hàm khởi tạo của lớp: `def __init__(self, event, anonymise=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self.event`, `self.fields`, `self.initial`, `self.instance`
- Hàm/phương thức được gọi: `_`, `_('Default (currently: {value})').format`, `bool`, `self.event.get_feature_flag`, `self.fields.get`, `self.fields.pop`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
- Phụ thuộc môi trường: Cấu hình / cờ tính năng của sự kiện; Ngôn ngữ / chuỗi dịch (translation)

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

### U067 `SubmissionOrgaForm._configure_attendee_signup_required`
`submission/interfaces/forms/submission.py:419-454` · phương thức · CC 13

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
