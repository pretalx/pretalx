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
- Mã unit: `V2-008`
- Tên unit: `ScheduleData.data`
- Loại: `thuộc tính (@property / @cached_property)`
- Vị trí: `src/pretalx/schedule/interfaces/exporters.py`, dòng `65`–`147` · Độ phức tạp (CC): `12`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  64 |     @cached_property
  65 |     def data(self):
  66 |         event = self.event
  67 |         schedule = self.schedule
  68 | 
  69 |         base_qs = (
  70 |             schedule.talks.all()
  71 |             if self.with_accepted
  72 |             else schedule.talks.filter(is_visible=True)
  73 |         ).filter(self.talks_filter or Q())
  74 |         talks = (
  75 |             base_qs.select_related(
  76 |                 "submission",
  77 |                 "submission__event",
  78 |                 "submission__submission_type",
  79 |                 "submission__track",
  80 |                 "room",
  81 |             )
  82 |             .with_sorted_speakers()
  83 |             .order_by("start")
  84 |         )
  85 |         if self.with_resources:
  86 |             talks = talks.prefetch_related("submission__resources")
  87 |         if self.with_tags:
  88 |             talks = talks.prefetch_related("submission__tags")
  89 |         if event.get_feature_flag("attendee_signup"):
  90 |             talks = annotate_slot_signup_status(talks)
  91 |         data = {
  92 |             current_date.date(): {
  93 |                 "index": index + 1,
  94 |                 "start": current_date.replace(hour=DAY_START_HOUR, minute=0).astimezone(
  95 |                     event.tz
  96 |                 ),
  97 |                 "end": current_date.replace(
  98 |                     hour=DAY_START_HOUR - 1, minute=59
  99 |                 ).astimezone(event.tz)
 100 |                 + dt.timedelta(days=1),
 101 |                 "first_start": None,
 102 |                 "last_end": None,
 103 |                 "rooms": {},
 104 |             }
 105 |             for index, current_date in enumerate(
 106 |                 event.datetime_from + dt.timedelta(days=days)
 107 |                 for days in range((event.date_to - event.date_from).days + 1)
 108 |             )
 109 |         }
 110 | 
 111 |         for talk in talks:
 112 |             if (
 113 |                 not talk.start
 114 |                 or not talk.room
 115 |                 or (not talk.submission and not self.with_breaks)
 116 |             ):
 117 |                 continue
 118 |             talk_date = talk.local_start.date()
 119 |             if talk.local_start.hour < 3 and talk_date != event.date_from:
 120 |                 talk_date -= dt.timedelta(days=1)
 121 |             day_data = data.get(talk_date)
 122 |             if not day_data:
 123 |                 continue
 124 |             if str(talk.room.name) not in day_data["rooms"]:
 125 |                 day_data["rooms"][str(talk.room.name)] = {
 126 |                     "id": talk.room.id,
 127 |                     "guid": talk.room.uuid,
 128 |                     "name": talk.room.name,
 129 |                     "description": talk.room.description,
 130 |                     "position": talk.room.position,
 131 |                     "talks": [talk],
 132 |                 }
 133 |             else:
 134 |                 day_data["rooms"][str(talk.room.name)]["talks"].append(talk)
 135 |             if not day_data["first_start"] or talk.start < day_data["first_start"]:
 136 |                 day_data["first_start"] = talk.start
 137 |             if not day_data["last_end"] or talk.local_end > day_data["last_end"]:
 138 |                 day_data["last_end"] = talk.local_end
 139 | 
 140 |         for day in data.values():
 141 |             day["rooms"] = sorted(
 142 |                 day["rooms"].values(),
 143 |                 key=lambda room: (
 144 |                     room["position"] if room["position"] is not None else room["id"]
 145 |                 ),
 146 |             )
 147 |         return data.values()
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def data(self)`
- Đường dẫn import: `pretalx.schedule.interfaces.exporters`
- Decorator: `cached_property`
- Thuộc lớp: `ScheduleData(BaseExporter)`
- Hàm khởi tạo của lớp: `def __init__(self, schedule, with_accepted=None, with_breaks=None, talks_filter=None, with_tags=None)`
- Thuộc tính `self` được đọc/gán: `self.event`, `self.schedule`, `self.talks_filter`, `self.with_accepted`, `self.with_breaks`, `self.with_resources`, `self.with_tags`
- Hàm/phương thức được gọi: `(schedule.talks.all() if self.with_accepted else schedule.t…`, `Q`, `annotate_slot_signup_status`, `base_qs.select_related`, `base_qs.select_related('submission', 'submission__event', '…`, `current_date.date`, `current_date.replace`, `current_date.replace(hour=DAY_START_HOUR - 1, minute=59).as…`, `current_date.replace(hour=DAY_START_HOUR, minute=0).astimez…`, `data.get`, `data.values`, `day['rooms'].values`, `day_data['rooms'][str(talk.room.name)]['talks'].append`, `dt.timedelta`, `enumerate`, `event.get_feature_flag`, `range`, `schedule.talks.all`, `schedule.talks.filter`, `sorted`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.db.models import Q`
  - `from django.utils.functional import cached_property`
  - `from pretalx.schedule.domain.queries.schedule import DAY_START_HOUR`
  - `from pretalx.submission.domain.queries.submission import annotate_slot_signup_status`
  - `import datetime as dt`
- Phụ thuộc môi trường: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.schedule.interfaces.exporters import ScheduleData; ScheduleData.data(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): annotate_slot_signup_status | truy cập CSDL qua ORM/transaction (thay bằng stub): Q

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

### V2-008 `ScheduleData.data`
`schedule/interfaces/exporters.py:65-147` · thuộc tính (@property / @cached_property) · CC 12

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
