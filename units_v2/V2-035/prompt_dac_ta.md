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
- Mã unit: `V2-035`
- Tên unit: `orga_events`
- Loại: `hàm`
- Vị trí: `src/pretalx/orga/context_processors.py`, dòng `23`–`82` · Độ phức tạp (CC): `7`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  23 | def orga_events(request):
  24 |     """Add data to all template contexts."""
  25 |     context = {"settings": settings}
  26 | 
  27 |     if not request.path.startswith("/orga/"):
  28 |         return {}
  29 | 
  30 |     if not getattr(request, "user", None) or not request.user.is_authenticated:
  31 |         return context
  32 | 
  33 |     if not getattr(request, "event", None):
  34 |         context["nav_global"] = [
  35 |             entry
  36 |             for entry in collect_signal(
  37 |                 nav_global, {"sender": None, "request": request}
  38 |             )
  39 |             if entry
  40 |         ]
  41 |         return context
  42 | 
  43 |     _nav_event = []
  44 |     for _, response in nav_event.send_robust(request.event, request=request):
  45 |         _nav_event += response if (response and isinstance(response, list)) else []
  46 | 
  47 |     context["nav_event"] = _nav_event
  48 |     context["nav_settings"] = collect_signal(
  49 |         nav_event_settings, {"sender": request.event, "request": request}
  50 |     )
  51 |     context["nav_settings_expanded"] = any(
  52 |         request.path == setting["url"] for setting in context["nav_settings"]
  53 |     )
  54 |     context["html_head"] = join_html_responses(
  55 |         html_head.send_robust(request.event, request=request)
  56 |     )
  57 | 
  58 |     # A session on the custom domain is needed for privileged views (seeing
  59 |     # anything before the event is public, seeing the WIP schedule).
  60 |     if request.event.custom_domain and (
  61 |         (
  62 |             not request.event.is_public
  63 |             and request.user.has_perm("event.view_event", request.event)
  64 |         )
  65 |         or request.user.has_perm("schedule.orga_view_schedule", request.event)
  66 |     ):
  67 |         child_session_key = f"child_session_{request.event.pk}"
  68 |         child_session = request.session.get(child_session_key)
  69 |         store = SessionStore()
  70 |         if not child_session or not store.exists(child_session):
  71 |             store[f"pretalx_event_access_{request.event.pk}"] = (
  72 |                 request.session.session_key
  73 |             )
  74 |             store.create()
  75 |             context["new_session"] = store.session_key
  76 |             request.session[child_session_key] = store.session_key
  77 |         else:
  78 |             context["new_session"] = child_session
  79 | 
  80 |     context["pagination_sizes"] = [50, 100, 250]
  81 | 
  82 |     return context
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def orga_events(request)`
- Đường dẫn import: `pretalx.orga.context_processors`
- Hàm/phương thức được gọi: `SessionStore`, `any`, `collect_signal`, `getattr`, `html_head.send_robust`, `isinstance`, `join_html_responses`, `nav_event.send_robust`, `request.path.startswith`, `request.session.get`, `request.user.has_perm`, `store.create`, `store.exists`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.conf import settings`
  - `from pretalx.common.signals import join_html_responses`
  - `from pretalx.orga.signals import html_head`
  - `from pretalx.orga.signals import nav_event`
  - `from pretalx.orga.signals import nav_event_settings`
  - `from pretalx.orga.signals import nav_global`
- Phụ thuộc môi trường: Đối tượng HTTP request (có thể tạo bằng make_request)
- Driver gọi trực tiếp: `from pretalx.orga.context_processors import orga_events; orga_events(...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): nav_event.send_robust, join_html_responses, html_head.send_robust | hàm/lớp/biến cùng module (thay bằng stub): collect_signal, SessionStore | gọi trên tham số đầu vào (driver truyền đối tượng giả): request.path.startswith, request.session.get, request.user.has_perm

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

### V2-035 `orga_events`
`orga/context_processors.py:23-82` · hàm · CC 7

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
