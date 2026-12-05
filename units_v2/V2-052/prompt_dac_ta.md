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
- Mã unit: `V2-052`
- Tên unit: `Command.build_event`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/create_test_event.py`, dòng `54`–`132` · Độ phức tạp (CC): `6`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  54 |     def build_event(self, end_stage, slug):
  55 |         administrators = User.objects.filter(is_administrator=True)
  56 |         if not administrators:
  57 |             self.stdout.write(
  58 |                 self.style.ERROR(
  59 |                     'Please run the "init" command to create an administrator user.'
  60 |                 )
  61 |             )
  62 |             return None
  63 |         organiser, team = create_organiser_with_team(
  64 |             name="DemoCon Org", slug=f"{slug}org", users=administrators
  65 |         )
  66 |         match end_stage:
  67 |             case "cfp":
  68 |                 event_start = now() + dt.timedelta(days=35)
  69 |             case "review":
  70 |                 event_start = now() + dt.timedelta(days=25)
  71 |             case "over":
  72 |                 event_start = now() - dt.timedelta(days=10)
  73 |             case _:  # end_stage == 'schedule'
  74 |                 event_start = now() - dt.timedelta(days=1)
  75 |         self.bs = self.fake.bs()
  76 |         self.catch_phrase = self.fake.catch_phrase()
  77 |         intro = f"We provide a {self.catch_phrase.lower()} to {self.bs}."
  78 |         disclaimer = """This is an automatically generated event to test and showcase pretalx features.
  79 | Feel free to look around, but don\'t be alarmed if something doesn\'t quite make sense. You can always create your own free test event at [pretalx.com](https://pretalx.com)!"""
  80 |         with scopes_disabled():
  81 |             event = create_event(
  82 |                 organiser=organiser,
  83 |                 locales=["en"],
  84 |                 name="DemoCon",
  85 |                 slug=slug,
  86 |                 is_public=True,
  87 |                 date_from=event_start.date(),
  88 |                 date_to=event_start.date() + dt.timedelta(days=2),
  89 |                 timezone="Europe/Berlin",
  90 |                 email=self.fake.user_name() + "@example.org",
  91 |                 primary_color=None if settings.DEBUG else self.fake.hex_color(),
  92 |                 locale="en",
  93 |                 landing_page_text=f"# Welcome to DemoCon!\n\n{intro}\n\n{disclaimer}",
  94 |             )
  95 |         with scope(event=event):
  96 |             team.limit_events.add(event)
  97 |             SubmissionType.objects.create(
  98 |                 event=event, name="Workshop", default_duration=90
  99 |             )
 100 | 
 101 |             event.display_settings["header_pattern"] = random.choice(  # noqa: S311  -- test data
 102 |                 ("plain", "pcb", "bubbles", "signal", "topo", "graph")
 103 |             )
 104 |             event.save()
 105 | 
 106 |             for _ in range(self.fake.random_int(min=2, max=5)):
 107 |                 Track.objects.create(
 108 |                     event=event,
 109 |                     name=self.fake.catch_phrase().split()[0],
 110 |                     color=self.fake.hex_color(),
 111 |                 )
 112 |             state = "open" if end_stage == "cfp" else "closed"
 113 |             event.cfp.headline = f"DemoCon submissions are {state}!"
 114 |             track_text = "\n".join(f"- {track.name}" for track in event.tracks.all())
 115 |             event.cfp.text = f"""This is the Call for Participation for DemoCon!\n\n{intro}\n\n
 116 | 
 117 | We are always on the look-out for speakers who can provide {self.fake.bs()} – if that is you, please submit a talk or a workshop! We accept submissions for the following tracks:
 118 | 
 119 | {track_text}
 120 | 
 121 | We explicitly encourage new speakers and multiple submissions per person.
 122 | If you have any interest in {self.fake.catch_phrase().lower()}, {self.fake.catch_phrase().lower()}, {self.fake.catch_phrase().lower()} – or something else you think matches our conference, please submit your proposal!
 123 | 
 124 | {disclaimer}
 125 | """
 126 |             event.cfp.deadline = event.datetime_from - dt.timedelta(days=60)
 127 |             event.cfp.save()
 128 |             event.settings.review_max_score = 2
 129 |             self.event = event
 130 |             self.build_room()
 131 |             self.build_room()
 132 |         return event
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def build_event(self, end_stage, slug)`
- Đường dẫn import: `pretalx.common.management.commands.create_test_event`
- Thuộc lớp: `Command(BaseCommand)`
- Thuộc tính `self` được đọc/gán: `self.bs`, `self.build_room`, `self.catch_phrase`, `self.event`, `self.fake`, `self.stdout`, `self.style`
- Hàm/phương thức được gọi: `'\n'.join`, `SubmissionType.objects.create`, `Track.objects.create`, `User.objects.filter`, `create_event`, `create_organiser_with_team`, `dt.timedelta`, `event.cfp.save`, `event.save`, `event.tracks.all`, `event_start.date`, `now`, `random.choice`, `range`, `scope`, `scopes_disabled`, `self.build_room`, `self.catch_phrase.lower`, `self.fake.bs`, `self.fake.catch_phrase`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.conf import settings`
  - `from django.utils.timezone import now`
  - `from django_scopes import scope`
  - `from django_scopes import scopes_disabled`
  - `from pretalx.event.domain.event import create_event`
  - `from pretalx.event.domain.organiser import create_organiser_with_team`
  - `from pretalx.person.models import User`
  - `from pretalx.submission.models import SubmissionType`
  - `from pretalx.submission.models import Track`
  - `import datetime as dt`
  - `import random`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.create_test_event import Command; Command.build_event(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `5` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): create_organiser_with_team, create_event | truy cập CSDL qua ORM/transaction (thay bằng stub): User.objects.filter, SubmissionType.objects.create, Track.objects.create | phương thức/thuộc tính của self/cls (đối tượng giả): self.fake.bs, self.fake.catch_phrase, self.stdout.write, self.build_room, self.style.ERROR, self.catch_phrase.lower, … (+5)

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

### V2-052 `Command.build_event`
`common/management/commands/create_test_event.py:54-132` · phương thức · CC 6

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
