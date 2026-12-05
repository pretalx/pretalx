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
- Mã unit: `V2-053`
- Tên unit: `Command.handle`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/init.py`, dòng `56`–`128` · Độ phức tạp (CC): `6`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  55 |     @transaction.atomic
  56 |     def handle(self, *args, **options):
  57 |         self.stdout.write(
  58 |             self.style.SUCCESS(
  59 |                 "\nWelcome to pretalx! This is my initialization command, please use it only once."
  60 |             )
  61 |         )
  62 | 
  63 |         if options["interactive"]:
  64 |             self.stdout.write(
  65 |                 "You can abort this command at any time using C-c, and it will save no data."
  66 |             )
  67 |         else:
  68 |             required_env_vars = (
  69 |                 "DJANGO_SUPERUSER_EMAIL",
  70 |                 "DJANGO_SUPERUSER_EMAIL",
  71 |                 organiser_name_env,
  72 |                 organiser_slug_env,
  73 |             )
  74 |             for env_var in required_env_vars:
  75 |                 if not environ.get(env_var):
  76 |                     self.stdout.write(
  77 |                         self.style.ERROR(
  78 |                             f"You must provide the environment variable {env_var} "
  79 |                             "if you run this command in non-interactive mode.\n"
  80 |                             "Please refer to the documentation: https://docs.pretalx.org/administrator/commands/#init"
  81 |                         )
  82 |                     )
  83 |                     sys.exit(-1)
  84 | 
  85 |         self.stdout.write(
  86 |             "\nLet's get you a user with the right to create new events and access every event on this pretalx instance."
  87 |         )
  88 |         call_command("createsuperuser", interactive=options["interactive"])
  89 | 
  90 |         user = User.objects.order_by("-id").filter(is_administrator=True).first()
  91 | 
  92 |         self.stdout.write(
  93 |             "\nLet's also create a first organiser: This will allow you to invite further people and create events."
  94 |         )
  95 |         self.stdout.write("\n")
  96 | 
  97 |         organiser_name = self.get_nonempty(
  98 |             f'Name (e.g. "{organiser_name_default}"): ',
  99 |             organiser_name_env if not options["interactive"] else None,
 100 |         )
 101 |         while True:
 102 |             organiser_slug = self.get_nonempty(
 103 |                 f'Slug (e.g. "{organiser_slug_default}", used in urls): ',
 104 |                 organiser_slug_env if not options["interactive"] else None,
 105 |             )
 106 |             try:
 107 |                 organiser, team = create_organiser_with_team(
 108 |                     name=organiser_name, slug=organiser_slug, users=[user]
 109 |                 )
 110 |             except ValidationError as error:
 111 |                 for message in error.messages:
 112 |                     self.stdout.write(self.style.ERROR(f"  {message}"))
 113 |                 if not options["interactive"]:
 114 |                     sys.exit(-1)
 115 |                 continue
 116 |             break
 117 | 
 118 |         event_url = urljoin(settings.SITE_URL, reverse("orga:event.create"))
 119 |         team_url = urljoin(
 120 |             settings.SITE_URL,
 121 |             reverse(
 122 |                 "orga:organiser.teams.update",
 123 |                 kwargs={"organiser": organiser.slug, "pk": team.pk},
 124 |             ),
 125 |         )
 126 |         self.stdout.write(self.style.SUCCESS("\nNow that this is done, you can:"))
 127 |         self.stdout.write(f" - Create your first event at {event_url}")
 128 |         self.stdout.write(f" - Invite somebody to the organiser team at {team_url}")
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def handle(self, *args, **options)`
- Đường dẫn import: `pretalx.common.management.commands.init`
- Decorator: `transaction.atomic`
- Thuộc lớp: `Command(BaseCommand)`
- Thuộc tính `self` được đọc/gán: `self.get_nonempty`, `self.stdout`, `self.style`
- Hàm/phương thức được gọi: `User.objects.order_by`, `User.objects.order_by('-id').filter`, `User.objects.order_by('-id').filter(is_administrator=True).…`, `call_command`, `create_organiser_with_team`, `environ.get`, `reverse`, `self.get_nonempty`, `self.stdout.write`, `self.style.ERROR`, `self.style.SUCCESS`, `sys.exit`, `urljoin`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.conf import settings`
  - `from django.core.exceptions import ValidationError`
  - `from django.core.management import call_command`
  - `from django.db import transaction`
  - `from django.urls import reverse`
  - `from os import environ`
  - `from pretalx.event.domain.organiser import create_organiser_with_team`
  - `from pretalx.person.models import User`
  - `from urllib.parse import urljoin`
  - `import sys`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.init import Command; Command.handle(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): create_organiser_with_team | truy cập CSDL qua ORM/transaction (thay bằng stub): User.objects.order_by('-id').filter(is_administrator=True).…, User.objects.order_by('-id').filter, User.objects.order_by, @transaction.atomic | phương thức/thuộc tính của self/cls (đối tượng giả): self.stdout.write, self.get_nonempty, self.style.SUCCESS, self.style.ERROR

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

### V2-053 `Command.handle`
`common/management/commands/init.py:56-128` · phương thức · CC 6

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
