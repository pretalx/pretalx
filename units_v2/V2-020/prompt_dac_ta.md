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
- Mã unit: `V2-020`
- Tên unit: `FormLoggingMixin.form_valid`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/views/generic.py`, dòng `134`–`168` · Độ phức tạp (CC): `8`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 134 |     def form_valid(self, form, skip_logging=False):
 135 |         _has_super = hasattr(super(), "form_valid")
 136 | 
 137 |         if skip_logging:
 138 |             if _has_super:
 139 |                 return super().form_valid(form)
 140 |             return self._save_form(form)
 141 | 
 142 |         old_data = None
 143 |         if (
 144 |             self.object
 145 |             and hasattr(self.object, "get_instance_data")
 146 |             and not self.object._state.adding
 147 |         ):
 148 |             old_object = self.object.__class__.objects.get(pk=self.object.pk)
 149 |             old_data = old_object.get_instance_data()
 150 | 
 151 |         result = super().form_valid(form) if _has_super else self._save_form(form)
 152 | 
 153 |         action = getattr(self, "action", getattr(self, "permission_action", None))
 154 |         if message := self.messages.get(action):
 155 |             messages.success(self.request, message)
 156 | 
 157 |         if form.has_changed() and hasattr(self.object, "log_action"):
 158 |             new_data = None
 159 |             if hasattr(self.object, "get_instance_data"):
 160 |                 new_data = self.object.get_instance_data()
 161 | 
 162 |             log_kwargs = self.get_log_kwargs()
 163 |             if old_data is not None and new_data is not None:
 164 |                 log_kwargs["old_data"] = old_data
 165 |                 log_kwargs["new_data"] = new_data
 166 | 
 167 |             self.object.log_action(self.get_log_action(), **log_kwargs)
 168 |         return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def form_valid(self, form, skip_logging=False)`
- Đường dẫn import: `pretalx.common.views.generic`
- Thuộc lớp: `FormLoggingMixin(object)`
- Thuộc tính `self` được đọc/gán: `self._save_form`, `self.get_log_action`, `self.get_log_kwargs`, `self.messages`, `self.object`, `self.request`
- Hàm/phương thức được gọi: `form.has_changed`, `getattr`, `hasattr`, `messages.success`, `old_object.get_instance_data`, `self._save_form`, `self.get_log_action`, `self.get_log_kwargs`, `self.messages.get`, `self.object.__class__.objects.get`, `self.object.get_instance_data`, `self.object.log_action`, `super`, `super().form_valid`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.contrib import messages`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.common.views.generic import FormLoggingMixin; FormLoggingMixin.form_valid(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức lớp cha qua super() (thay bằng stub): super().form_valid | phương thức/thuộc tính của self/cls (đối tượng giả): self._save_form, self.object.__class__.objects.get, self.messages.get, self.get_log_kwargs, self.object.log_action, self.object.get_instance_data, … (+1) | gọi trên tham số đầu vào (driver truyền đối tượng giả): form.has_changed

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

### V2-020 `FormLoggingMixin.form_valid`
`common/views/generic.py:134-168` · phương thức · CC 8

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
