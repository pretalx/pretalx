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
- Mã unit: `U004`
- Tên unit: `build_widget_data`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/interfaces/widget.py`, dòng `9`–`145` · Độ phức tạp (CC): `29`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
   9 | def build_widget_data(
  10 |     schedule,
  11 |     all_talks=False,
  12 |     filter_updated=None,
  13 |     all_rooms=False,
  14 |     include_blockers=False,
  15 | ):
  16 |     talks = (
  17 |         schedule.talks.all() if all_talks else schedule.talks.filter(is_visible=True)
  18 |     )
  19 |     if not include_blockers:
  20 |         talks = talks.exclude(slot_type=SlotType.BLOCKER)
  21 |     if filter_updated:
  22 |         talks = talks.filter(updated__gte=filter_updated)
  23 |     talks = (
  24 |         talks.select_related(
  25 |             "submission",
  26 |             "room",
  27 |             "submission__track",
  28 |             "submission__event",
  29 |             "submission__submission_type",
  30 |         )
  31 |         .prefetch_related("submission__tags")
  32 |         .with_sorted_speakers()
  33 |     )
  34 |     show_signup = schedule.event.get_feature_flag("attendee_signup")
  35 |     if show_signup:
  36 |         talks = annotate_slot_signup_status(talks)
  37 |     talks = talks.order_by("start")
  38 |     all_event_rooms = list(rooms_for_schedule(schedule))
  39 |     rooms = set(all_event_rooms) if all_rooms else set()
  40 |     tracks = set()
  41 |     tags = set()
  42 |     speakers = set()
  43 |     result = {
  44 |         "talks": [],
  45 |         "version": schedule.version,
  46 |         "schedule_id": schedule.pk,
  47 |         "timezone": schedule.event.timezone,
  48 |         "event_start": schedule.event.date_from.isoformat(),
  49 |         "event_end": schedule.event.date_to.isoformat(),
  50 |     }
  51 |     show_do_not_record = schedule.event.cfp.request_do_not_record
  52 |     for talk in talks:
  53 |         if talk.room:
  54 |             rooms.add(talk.room)
  55 |         if talk.submission:
  56 |             if not talk.submission.get_duration() and not (talk.start and talk.end):
  57 |                 continue
  58 |             tracks.add(talk.submission.track)
  59 |             speakers |= set(talk.submission.sorted_speakers)
  60 |             public_tags = talk.submission.public_tags
  61 |             tags.update(public_tags)
  62 |             talk_data = {
  63 |                 "code": talk.submission.code,
  64 |                 "id": talk.id,
  65 |                 "title": talk.submission.title,
  66 |                 "abstract": talk.submission.abstract,
  67 |                 "speakers": [
  68 |                     speaker.code for speaker in talk.submission.sorted_speakers
  69 |                 ],
  70 |                 "track": talk.submission.track_id,
  71 |                 "start": talk.local_start,
  72 |                 "end": talk.local_end,
  73 |                 "room": talk.room_id,
  74 |                 "duration": talk.submission.get_duration(),
  75 |                 "updated": talk.updated.isoformat(),
  76 |                 "content_locale": talk.submission.content_locale,
  77 |                 "content_lang": talk.submission.content_language_tag,
  78 |                 "tags": [tag.pk for tag in public_tags],
  79 |             }
  80 |             if all_talks:
  81 |                 talk_data["state"] = talk.submission.state
  82 |             if show_do_not_record:
  83 |                 talk_data["do_not_record"] = talk.submission.do_not_record
  84 |             if show_signup:
  85 |                 talk_data["signup_status"] = talk.signup_status
  86 |             result["talks"].append(talk_data)
  87 |         else:
  88 |             result["talks"].append(
  89 |                 {
  90 |                     "id": talk.id,
  91 |                     "title": talk.description,
  92 |                     "start": talk.start,
  93 |                     "end": talk.local_end,
  94 |                     "room": talk.room_id,
  95 |                     "slot_type": talk.slot_type,
  96 |                 }
  97 |             )
  98 |     tracks.discard(None)
  99 |     tracks = sorted(tracks, key=lambda track: track.position or 0)
 100 |     result["tracks"] = [
 101 |         {
 102 |             "id": track.id,
 103 |             "name": track.name,
 104 |             "description": track.description,
 105 |             "color": track.color,
 106 |         }
 107 |         for track in tracks
 108 |     ]
 109 |     result["tags"] = [
 110 |         {"id": tag.pk, "name": tag.tag, "color": tag.color}
 111 |         for tag in sorted(tags, key=lambda tag: tag.tag.lower())
 112 |     ]
 113 |     result["rooms"] = [
 114 |         {"id": room.id, "name": room.name, "description": room.description}
 115 |         for room in all_event_rooms
 116 |         if room in rooms
 117 |     ]
 118 |     include_avatar = schedule.event.cfp.request_avatar
 119 |     result["speakers"] = [
 120 |         {
 121 |             "code": speaker.code,
 122 |             "name": speaker.get_display_name(),
 123 |             "avatar": (
 124 |                 speaker.get_avatar_url(event=schedule.event) or None
 125 |                 if include_avatar
 126 |                 else None
 127 |             ),
 128 |             "avatar_thumbnail_default": (
 129 |                 speaker.profile_picture.get_avatar_url(
 130 |                     event=schedule.event, thumbnail="default"
 131 |                 )
 132 |                 if include_avatar and speaker.profile_picture_id
 133 |                 else None
 134 |             ),
 135 |             "avatar_thumbnail_tiny": (
 136 |                 speaker.profile_picture.get_avatar_url(
 137 |                     event=schedule.event, thumbnail="tiny"
 138 |                 )
 139 |                 if include_avatar and speaker.profile_picture_id
 140 |                 else None
 141 |             ),
 142 |         }
 143 |         for speaker in speakers
 144 |     ]
 145 |     return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def build_widget_data(schedule, all_talks=False, filter_updated=None, all_rooms=False, include_blockers=False)`
- Đường dẫn import: `pretalx.schedule.interfaces.widget`
- Hàm/phương thức được gọi: `annotate_slot_signup_status`, `list`, `result['talks'].append`, `rooms.add`, `rooms_for_schedule`, `schedule.event.date_from.isoformat`, `schedule.event.date_to.isoformat`, `schedule.event.get_feature_flag`, `schedule.talks.all`, `schedule.talks.filter`, `set`, `sorted`, `speaker.get_avatar_url`, `speaker.get_display_name`, `speaker.profile_picture.get_avatar_url`, `tag.tag.lower`, `tags.update`, `talk.submission.get_duration`, `talk.updated.isoformat`, `talks.exclude`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from pretalx.schedule.domain.room import rooms_for_schedule`
  - `from pretalx.schedule.enums import SlotType`
  - `from pretalx.submission.domain.queries.submission import annotate_slot_signup_status`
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

### U004 `build_widget_data`
`schedule/interfaces/widget.py:9-145` · hàm · CC 29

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
