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
- Mã unit: `V2-067`
- Tên unit: `task_export_schedule_html`
- Loại: `hàm`
- Vị trí: `src/pretalx/agenda/tasks.py`, dòng `18`–`54` · Độ phức tạp (CC): `5`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  17 | @app.task(name="pretalx.agenda.export_schedule_html")
  18 | def task_export_schedule_html(*, event_id, cached_file_id=None):
  19 |     from pretalx.agenda.html_export import export_event_html, get_export_zip_path  # noqa: PLC0415 -- slow import
  20 |     from pretalx.common.models.file import CachedFile  # noqa: PLC0415 -- leaf
  21 |     from pretalx.event.models import Event  # noqa: PLC0415 -- leaf
  22 | 
  23 |     with scopes_disabled():
  24 |         event = (
  25 |             Event.objects.prefetch_related("submissions").filter(pk=event_id).first()
  26 |         )
  27 |     if not event:
  28 |         LOGGER.error("Could not find Event ID %s for export.", event_id)
  29 |         return None
  30 | 
  31 |     with scope(event=event):
  32 |         if not event.current_schedule:
  33 |             LOGGER.error(
  34 |                 "Event %s could not be exported: it has no schedule.", event.slug
  35 |             )
  36 |             return None
  37 | 
  38 |     cached_file = CachedFile.objects.filter(id=cached_file_id).first()
  39 |     if cached_file_id and not cached_file:
  40 |         LOGGER.error("CachedFile %s could not be found.", cached_file_id)
  41 |         return None
  42 | 
  43 |     export_event_html(event, as_zip=True)
  44 | 
  45 |     if cached_file:
  46 |         zip_path = get_export_zip_path(event)
  47 |         try:
  48 |             with zip_path.open("rb") as f:
  49 |                 cached_file.file.save(cached_file.filename, File(f))
  50 |             zip_path.unlink(missing_ok=True)
  51 |         except FileNotFoundError:
  52 |             LOGGER.exception("Export zip not found at %s", zip_path)
  53 |             return None
  54 |         return cached_file_id
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def task_export_schedule_html(*, event_id, cached_file_id=None)`
- Đường dẫn import: `pretalx.agenda.tasks`
- Decorator: `app.task(name='pretalx.agenda.export_schedule_html')`
- Hàm/phương thức được gọi: `CachedFile.objects.filter`, `CachedFile.objects.filter(id=cached_file_id).first`, `Event.objects.prefetch_related`, `Event.objects.prefetch_related('submissions').filter`, `Event.objects.prefetch_related('submissions').filter(pk=eve…`, `File`, `LOGGER.error`, `LOGGER.exception`, `app.task`, `cached_file.file.save`, `export_event_html`, `get_export_zip_path`, `scope`, `scopes_disabled`, `zip_path.open`, `zip_path.unlink`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.core.files import File`
  - `from django_scopes import scope`
  - `from django_scopes import scopes_disabled`
  - `from pretalx.celery_app import app`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.agenda.tasks import task_export_schedule_html; task_export_schedule_html(...)`
- Số lời gọi cần thay bằng stub: `10` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): app.task, export_event_html, get_export_zip_path | hàm/lớp/biến cùng module (thay bằng stub): LOGGER.error, LOGGER.exception | truy cập CSDL qua ORM/transaction (thay bằng stub): CachedFile.objects.filter(id=cached_file_id).first, Event.objects.prefetch_related('submissions').filter(pk=eve…, CachedFile.objects.filter, Event.objects.prefetch_related('submissions').filter, Event.objects.prefetch_related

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

### V2-067 `task_export_schedule_html`
`agenda/tasks.py:18-54` · hàm · CC 5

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
