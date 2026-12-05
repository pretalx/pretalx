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
- Mã unit: `V2-010`
- Tên unit: `LogMixin.log_action`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/models/mixins.py`, dòng `71`–`120` · Độ phức tạp (CC): `11`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  71 |     def log_action(
  72 |         self,
  73 |         action,
  74 |         data=None,
  75 |         person=None,
  76 |         orga=False,
  77 |         content_object=None,
  78 |         old_data=None,
  79 |         new_data=None,
  80 |     ):
  81 |         if self._state.adding or not isinstance(self.pk, int):
  82 |             return
  83 | 
  84 |         if action.startswith("."):
  85 |             if self.log_prefix:
  86 |                 action = f"{self.log_prefix}{action}"
  87 |             else:
  88 |                 return
  89 | 
  90 |         if old_data is not None or new_data is not None:
  91 |             from pretalx.common.log import compute_log_changes  # noqa: PLC0415 -- thin method
  92 | 
  93 |             changes = compute_log_changes(
  94 |                 drop_sensitive_keys(old_data), drop_sensitive_keys(new_data)
  95 |             )
  96 |             if not changes and not data:
  97 |                 return
  98 |             if changes:
  99 |                 if data is None:
 100 |                     data = {}
 101 |                 data["changes"] = changes
 102 | 
 103 |         if data:
 104 |             if not isinstance(data, dict):
 105 |                 raise TypeError(
 106 |                     f"Logged data should always be a dictionary, not {type(data)}."
 107 |                 )
 108 |             for key in data:
 109 |                 if is_sensitive_key(key):
 110 |                     data[key] = "********" if data[key] else data[key]
 111 |             data = json_roundtrip(data)
 112 | 
 113 |         return ActivityLog.objects.create(
 114 |             person=person,
 115 |             content_object=content_object or self,
 116 |             action_type=action,
 117 |             data=data,
 118 |             is_orga_action=orga,
 119 |             **self._log_event_kwargs(),
 120 |         )
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def log_action(self, action, data=None, person=None, orga=False, content_object=None, old_data=None, new_data=None)`
- Đường dẫn import: `pretalx.common.models.mixins`
- Thuộc lớp: `LogMixin(object)`
- Thuộc tính `self` được đọc/gán: `self._log_event_kwargs`, `self._state`, `self.log_prefix`, `self.pk`
- Hàm/phương thức được gọi: `ActivityLog.objects.create`, `TypeError`, `action.startswith`, `compute_log_changes`, `drop_sensitive_keys`, `is_sensitive_key`, `isinstance`, `json_roundtrip`, `self._log_event_kwargs`, `type`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from pretalx.common.models.log import ActivityLog`
  - `from pretalx.common.text.serialize import json_roundtrip`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.models.mixins import LogMixin; LogMixin.log_action(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): compute_log_changes, json_roundtrip | hàm/lớp/biến cùng module (thay bằng stub): drop_sensitive_keys, is_sensitive_key | truy cập CSDL qua ORM/transaction (thay bằng stub): ActivityLog.objects.create | phương thức/thuộc tính của self/cls (đối tượng giả): self._log_event_kwargs | gọi trên tham số đầu vào (driver truyền đối tượng giả): action.startswith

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

### V2-010 `LogMixin.log_action`
`common/models/mixins.py:71-120` · phương thức · CC 11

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
