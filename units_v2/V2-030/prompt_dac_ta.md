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
- Mã unit: `V2-030`
- Tên unit: `ActionsColumn.render`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/columns.py`, dòng `376`–`418` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 376 |     def render(self, record, table, **kwargs):
 377 |         if not self.actions or not getattr(record, "pk", None):
 378 |             return ""
 379 | 
 380 |         request = getattr(table, "context", {}).get("request")
 381 |         user = getattr(table, "user", None) or getattr(request, "user", None)
 382 | 
 383 |         buttons = ""
 384 |         menu_items = ""
 385 |         danger_items = ""
 386 |         for action in self._visible_actions(record, table, user):
 387 |             url = self._get_url(action, record, request)
 388 |             label = action.get("label")
 389 |             if action.get("destructive"):
 390 |                 danger_items += self._render_menu_item(
 391 |                     action, record, url, label or action.get("title")
 392 |                 )
 393 |                 continue
 394 |             if action.get("as_button", True):
 395 |                 buttons += self._render_button(action, record, url, label)
 396 |             if action.get("in_menu", True) and (text := action.get("title") or label):
 397 |                 menu_items += self._render_menu_item(action, record, url, text)
 398 | 
 399 |         menu = ""
 400 |         if menu_items or danger_items:
 401 |             divider = "<hr>" if menu_items and danger_items else ""
 402 |             menu = self.render_component(
 403 |                 "common/ui/dropdown_menu.html",
 404 |                 {
 405 |                     "align": "sw",
 406 |                     "label": self.menu_label,
 407 |                     "caret": "",
 408 |                     "trigger_class": "table-action table-action-menu",
 409 |                     "trigger": mark_safe(  # noqa: S308  -- static icon markup
 410 |                         '<i class="fa fa-ellipsis-h"></i>'
 411 |                     ),
 412 |                     "children": mark_safe(  # noqa: S308  -- rendered by the entry component
 413 |                         f"{menu_items}{divider}{danger_items}"
 414 |                     ),
 415 |                 },
 416 |             )
 417 |         html = f'<div class="action-column">{buttons}{menu}</div>'
 418 |         return mark_safe(html)  # noqa: S308  -- built from escaped URLs and static markup
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def render(self, record, table, **kwargs)`
- Đường dẫn import: `pretalx.common.tables.columns`
- Thuộc lớp: `ActionsColumn(tables.Column)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, actions=None, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._get_url`, `self._render_button`, `self._render_menu_item`, `self._visible_actions`, `self.actions`, `self.menu_label`, `self.render_component`
- Hàm/phương thức được gọi: `action.get`, `getattr`, `getattr(table, 'context', {}).get`, `mark_safe`, `self._get_url`, `self._render_button`, `self._render_menu_item`, `self._visible_actions`, `self.render_component`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.safestring import mark_safe`
- Phụ thuộc môi trường: Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.common.tables.columns import ActionsColumn; ActionsColumn.render(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `0` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức/thuộc tính của self/cls (đối tượng giả): self._visible_actions, self._get_url, self.render_component, self._render_menu_item, self._render_button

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

### V2-030 `ActionsColumn.render`
`common/tables/columns.py:376-418` · phương thức · CC 7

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
