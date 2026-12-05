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
- Mã unit: `V2-009`
- Tên unit: `Command.handle`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/shell.py`, dòng `59`–`141` · Độ phức tạp (CC): `11`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  59 |     def handle(self, *args, **options):
  60 |         if self.is_non_interactive(options):
  61 |             options["verbosity"] = 0
  62 | 
  63 |         if options.pop("print_sql", None):
  64 |             connection.force_debug_cursor = True
  65 |             logger = logging.getLogger("django.db.backends")
  66 |             logger.setLevel(logging.DEBUG)
  67 |             # Further configuration for logger handler can be added here if needed
  68 |             # For example, to ensure output goes to stdout/stderr:
  69 |             if not logger.handlers:
  70 |                 handler = logging.StreamHandler()
  71 |                 logger.addHandler(handler)
  72 | 
  73 |         if options.pop("unsafe_disable_scopes", None):
  74 |             with scopes_disabled():
  75 |                 return super().handle(*args, **options)
  76 | 
  77 |         event_slug_str = options.pop("event", None)
  78 |         if not event_slug_str:
  79 |             self.stdout.write(
  80 |                 self.style.ERROR(
  81 |                     "Call this command with an --event or disable scoping with --unsafe-disable-scopes!"
  82 |                 )
  83 |             )
  84 |             sys.exit(-1)
  85 | 
  86 |         event = Event.objects.filter(slug__iexact=event_slug_str.strip()).first()
  87 |         if not event:
  88 |             self.stdout.write(self.style.ERROR("Event not found!"))
  89 |             sys.exit(-1)
  90 |         self.scoped_event = event
  91 | 
  92 |         if (
  93 |             options["no_startup"]
  94 |             or os.environ.get("PYTHONSTARTUP")
  95 |             or self.is_non_interactive(options)
  96 |         ):
  97 |             # The user wants to skip startup execution or has their own startup file,
  98 |             # or we aren’t opening an interactive shell at all.
  99 |             with scope(event=event):
 100 |                 return super().handle(*args, **options)
 101 | 
 102 |         # We’re setting the local event variable to the scoped event in a namedtempfile
 103 |         # and are setting that to os.environ
 104 |         runline = f"event = Event.objects.get(slug='{event.slug}')"
 105 |         startup_file_name = None
 106 | 
 107 |         try:
 108 |             with tempfile.NamedTemporaryFile(
 109 |                 mode="w+", suffix=".py", delete=False
 110 |             ) as f:
 111 |                 startup_file_name = f.name
 112 |                 f.write(runline)
 113 |             os.environ["PYTHONSTARTUP"] = startup_file_name
 114 |             use_ipython_style = False
 115 |             interface = options.get("interface")
 116 |             if interface not in ("bpython", "python"):
 117 |                 with suppress(ImportError):
 118 |                     import IPython  # noqa: F401, PLC0415 -- optional dependency
 119 | 
 120 |                     use_ipython_style = True
 121 | 
 122 |             if use_ipython_style:
 123 |                 self.stdout.write(self.style.SUCCESS("In [0]: ") + "event")
 124 |                 self.stdout.write(self.style.ERROR("Out[0]: ") + repr(event))
 125 |             else:
 126 |                 self.stdout.write(self.style.SUCCESS(">>> event"))
 127 |                 self.stdout.write(self.style.SUCCESS(repr(event)))
 128 |             self.stdout.write()
 129 | 
 130 |             with scope(event=event):
 131 |                 return super().handle(*args, **options)
 132 |         finally:
 133 |             if (
 134 |                 "PYTHONSTARTUP" in os.environ
 135 |             ):  # pragma: no branch -- only untaken on tempfile creation failure
 136 |                 del os.environ["PYTHONSTARTUP"]
 137 | 
 138 |             if startup_file_name:
 139 |                 startup_file = Path(startup_file_name)
 140 |                 if startup_file.exists():
 141 |                     startup_file.unlink()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def handle(self, *args, **options)`
- Đường dẫn import: `pretalx.common.management.commands.shell`
- Thuộc lớp: `Command(shell.Command)`
- Thuộc tính `self` được đọc/gán: `self.is_non_interactive`, `self.scoped_event`, `self.stdout`, `self.style`
- Hàm/phương thức được gọi: `Event.objects.filter`, `Event.objects.filter(slug__iexact=event_slug_str.strip()).f…`, `Path`, `event_slug_str.strip`, `f.write`, `logger.addHandler`, `logger.setLevel`, `logging.StreamHandler`, `logging.getLogger`, `options.get`, `options.pop`, `os.environ.get`, `repr`, `scope`, `scopes_disabled`, `self.is_non_interactive`, `self.stdout.write`, `self.style.ERROR`, `self.style.SUCCESS`, `startup_file.exists`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from contextlib import suppress`
  - `from django.db import connection`
  - `from django_scopes import scope`
  - `from django_scopes import scopes_disabled`
  - `from pathlib import Path`
  - `from pretalx.event.models import Event`
  - `import logging`
  - `import os`
  - `import sys`
  - `import tempfile`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.shell import Command; Command.handle(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `3` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Event.objects.filter(slug__iexact=event_slug_str.strip()).f…, Event.objects.filter | phương thức lớp cha qua super() (thay bằng stub): super().handle | phương thức/thuộc tính của self/cls (đối tượng giả): self.is_non_interactive, self.stdout.write, self.style.ERROR, self.style.SUCCESS | gọi trên tham số đầu vào (driver truyền đối tượng giả): options.pop, options.get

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

### V2-009 `Command.handle`
`common/management/commands/shell.py:59-141` · phương thức · CC 11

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
