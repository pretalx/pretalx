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
- Mã unit: `U076`
- Tên unit: `update_check`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/update_check.py`, dòng `65`–`118` · Độ phức tạp (CC): `12`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  63 | @app.task(name="pretalx.common.update_check")
  64 | @scopes_disabled()
  65 | def update_check():
  66 |     gs = GlobalSettings()
  67 | 
  68 |     if not gs.settings.update_check_enabled:
  69 |         return
  70 | 
  71 |     if not gs.settings.update_check_id:
  72 |         gs.settings.set("update_check_id", uuid.uuid4().hex)
  73 | 
  74 |     if "runserver" in sys.argv or "devserver" in sys.argv:
  75 |         gs.settings.set("update_check_last", now())
  76 |         gs.settings.set("update_check_result", {"error": "development"})
  77 |         return
  78 | 
  79 |     check_payload = {
  80 |         "id": gs.settings.update_check_id,
  81 |         "version": pretalx_version,
  82 |         "python_version": get_python_version(),
  83 |         "database": get_database_info(),
  84 |         "events": {
  85 |             "total": Event.objects.count(),
  86 |             "public": Event.objects.filter(is_public=True).count(),
  87 |         },
  88 |         "plugins": [
  89 |             {"name": plugin.module, "version": plugin.version}
  90 |             for plugin in get_all_plugins()
  91 |         ],
  92 |     }
  93 |     try:
  94 |         response = urllib3.request(
  95 |             "POST",
  96 |             "https://pretalx.com/.update_check/",
  97 |             json=check_payload,
  98 |             timeout=30,
  99 |             retries=False,
 100 |         )
 101 |     except urllib3.exceptions.HTTPError:
 102 |         gs.settings.set("update_check_last", now())
 103 |         gs.settings.set("update_check_result", {"error": "unavailable"})
 104 |         return
 105 | 
 106 |     gs.settings.set("update_check_last", now())
 107 |     if response.status != 200:
 108 |         gs.settings.set("update_check_result", {"error": "http_error"})
 109 |         return
 110 | 
 111 |     rdata = response.json()
 112 |     update_available = rdata["version"]["updatable"] or any(
 113 |         plugin["updatable"] for plugin in rdata["plugins"].values()
 114 |     )
 115 |     gs.settings.set("update_check_result_warning", update_available)
 116 |     if update_available and rdata != gs.settings.update_check_result:
 117 |         send_update_notification_email()
 118 |     gs.settings.set("update_check_result", rdata)
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def update_check()`
- Đường dẫn import: `pretalx.common.update_check`
- Decorator: `app.task(name='pretalx.common.update_check'), scopes_disabled()`
- Hàm/phương thức được gọi: `Event.objects.count`, `Event.objects.filter`, `Event.objects.filter(is_public=True).count`, `GlobalSettings`, `any`, `app.task`, `get_all_plugins`, `get_database_info`, `get_python_version`, `gs.settings.set`, `now`, `rdata['plugins'].values`, `response.json`, `scopes_disabled`, `send_update_notification_email`, `urllib3.request`, `uuid.uuid4`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.timezone import now`
  - `from django_scopes import scopes_disabled`
  - `from pretalx import __version__ as pretalx_version`
  - `from pretalx.celery_app import app`
  - `from pretalx.common.models.settings import GlobalSettings`
  - `from pretalx.common.plugins import get_all_plugins`
  - `from pretalx.event.models import Event`
  - `import sys`
  - `import urllib3`
  - `import uuid`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U076 `update_check`
`common/update_check.py:65-118` · hàm · CC 12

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
