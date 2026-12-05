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
- Mã unit: `V2-032`
- Tên unit: `PretalxTable.configure`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/table.py`, dòng `530`–`578` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 530 |     def configure(self, request):
 531 |         columns = None
 532 |         ordering = None
 533 |         page_size = None
 534 |         # The print view (only ever accessed via HTMX) can override the
 535 |         # user’s saved column preferences.
 536 |         if request.headers.get("HX-Pretalx-Print"):
 537 |             available = set(self.columns.names())
 538 |             override_columns = [
 539 |                 c for c in request.GET.getlist("print") if c and c in available
 540 |             ]
 541 |         else:
 542 |             override_columns = []
 543 | 
 544 |         # If an ordering has been specified as a query parameter, save it as the
 545 |         # user's preferred ordering for this table.
 546 |         if request.user.is_authenticated:
 547 |             preferences = request.user.get_event_preferences(self.event)
 548 |             saved_ordering = preferences.get(f"tables.{self.name}.ordering")
 549 | 
 550 |             if new_ordering := request.GET.getlist(self.prefixed_order_by_field):
 551 |                 ordering = self._merge_ordering(new_ordering, saved_ordering)
 552 |                 if ordering := self._validate_ordering(ordering):
 553 |                     preferences.set(
 554 |                         f"tables.{self.name}.ordering", ordering, commit=True
 555 |                     )
 556 |             else:
 557 |                 # Validate saved ordering in case columns have been removed
 558 |                 # (e.g., deleted questions)
 559 |                 ordering = self._validate_ordering(saved_ordering)
 560 | 
 561 |             columns = preferences.get(f"tables.{self.name}.columns")
 562 |             page_size = preferences.get(f"tables.{self.name}.page_size")
 563 | 
 564 |         if override_columns:
 565 |             columns = override_columns
 566 |         columns = columns or self.default_columns
 567 |         self._set_columns(columns)
 568 |         self._prefetch_column_data()
 569 | 
 570 |         if ordering:
 571 |             # Apply our custom ordering that handles multi-column sorting with
 572 |             # function-based columns correctly. We modify the underlying queryset
 573 |             # directly and set _order_by for display purposes only.
 574 |             self.data.data = self._apply_ordering(self.data.data, ordering)
 575 |             self._order_by = OrderByTuple(ordering)
 576 |             self._ordering_applied = True
 577 | 
 578 |         return page_size
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def configure(self, request)`
- Đường dẫn import: `pretalx.common.tables.table`
- Thuộc lớp: `PretalxTable(BaseTable)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event=None, user=None, has_update_permission=None, has_delete_permission=None, filterset=None, for_export=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._apply_ordering`, `self._merge_ordering`, `self._order_by`, `self._ordering_applied`, `self._prefetch_column_data`, `self._set_columns`, `self._validate_ordering`, `self.columns`, `self.data`, `self.default_columns`, `self.event`, `self.name`, `self.prefixed_order_by_field`
- Hàm/phương thức được gọi: `OrderByTuple`, `preferences.get`, `preferences.set`, `request.GET.getlist`, `request.headers.get`, `request.user.get_event_preferences`, `self._apply_ordering`, `self._merge_ordering`, `self._prefetch_column_data`, `self._set_columns`, `self._validate_ordering`, `self.columns.names`, `set`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django_tables2.utils import OrderByTuple`
- Phụ thuộc môi trường: Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.common.tables.table import PretalxTable; PretalxTable.configure(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `0` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức/thuộc tính của self/cls (đối tượng giả): self._set_columns, self._prefetch_column_data, self._apply_ordering, self.columns.names, self._merge_ordering, self._validate_ordering | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.headers.get, request.user.get_event_preferences, request.GET.getlist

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

### V2-032 `PretalxTable.configure`
`common/tables/table.py:530-578` · phương thức · CC 7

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
