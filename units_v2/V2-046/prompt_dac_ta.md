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
- Mã unit: `V2-046`
- Tên unit: `InfoStep.get_resource_formset`
- Loại: `phương thức`
- Vị trí: `src/pretalx/cfp/flow/steps.py`, dòng `106`–`132` · Độ phức tạp (CC): `6`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 106 |     def get_resource_formset(self, submission, from_storage=False):
 107 |         if not self._resources_enabled:
 108 |             return None
 109 |         queryset = submission.resources.all() if submission else Resource.objects.none()
 110 |         formset_class = modelformset_factory(
 111 |             Resource, form=ResourceForm, can_delete=True, extra=0
 112 |         )
 113 |         if self.request.method == "POST" and not from_storage:
 114 |             # Merge stored session files for resources that weren't re-uploaded
 115 |             files = self.request.FILES.copy()
 116 |             for key, value in self._get_stored_resource_files().items():
 117 |                 if key not in files:
 118 |                     files[key] = value
 119 |             return formset_class(
 120 |                 data=self.request.POST,
 121 |                 files=files,
 122 |                 queryset=queryset,
 123 |                 prefix="resource",
 124 |             )
 125 |         stored = self.cfp_session.get("data", {}).get("info__resources", {})
 126 |         if stored:
 127 |             data = QueryDict(mutable=True)
 128 |             data.update(stored)
 129 |             return formset_class(
 130 |                 data=data, files=self.get_files(), queryset=queryset, prefix="resource"
 131 |             )
 132 |         return formset_class(queryset=queryset, prefix="resource")
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_resource_formset(self, submission, from_storage=False)`
- Đường dẫn import: `pretalx.cfp.flow.steps`
- Thuộc lớp: `InfoStep(DedraftMixin, FormFlowStep)`
- Thuộc tính `self` được đọc/gán: `self._get_stored_resource_files`, `self._resources_enabled`, `self.cfp_session`, `self.get_files`, `self.request`
- Hàm/phương thức được gọi: `QueryDict`, `Resource.objects.none`, `data.update`, `formset_class`, `modelformset_factory`, `self._get_stored_resource_files`, `self._get_stored_resource_files().items`, `self.cfp_session.get`, `self.cfp_session.get('data', {}).get`, `self.get_files`, `self.request.FILES.copy`, `submission.resources.all`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.forms.models import modelformset_factory`
  - `from django.http import QueryDict`
  - `from pretalx.submission.interfaces.forms import ResourceForm`
  - `from pretalx.submission.models import Resource`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.cfp.flow.steps import InfoStep; InfoStep.get_resource_formset(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Resource.objects.none | phương thức/thuộc tính của self/cls (đối tượng giả): self.cfp_session.get('data', {}).get, self.request.FILES.copy, self._get_stored_resource_files().items, self.cfp_session.get, self._get_stored_resource_files, self.get_files | gọi trên tham số đầu vào (driver truyền đối tượng giả): submission.resources.all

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

### V2-046 `InfoStep.get_resource_formset`
`cfp/flow/steps.py:106-132` · phương thức · CC 6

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
