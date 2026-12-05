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
- Mã unit: `U048`
- Tên unit: `build_changelog`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/changelog.py`, dòng `11`–`62` · Độ phức tạp (CC): `15`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  11 | def build_changelog(event, limit=None):
  12 |     """Return released schedules of ``event`` hydrated for changelog-style
  13 |     presentation (used by the Atom feed).
  14 |     """
  15 |     schedules = list(published_schedules(event))
  16 |     if not schedules:
  17 |         return schedules
  18 |     if limit:
  19 |         schedules = schedules[: limit + 1]
  20 | 
  21 |     for i, schedule in enumerate(schedules):
  22 |         schedule.__dict__["previous_schedule"] = (
  23 |             schedules[i + 1] if i + 1 < len(schedules) else None
  24 |         )
  25 | 
  26 |     slots = list(
  27 |         TalkSlot.objects.filter(
  28 |             schedule_id__in=[s.pk for s in schedules],
  29 |             room__isnull=False,
  30 |             start__isnull=False,
  31 |             is_visible=True,
  32 |             submission__isnull=False,
  33 |         )
  34 |     )
  35 | 
  36 |     # We populate rooms and submissions manually, as otherwise the query will
  37 |     # return each room and each submission roughly once per version, resulting
  38 |     # in tens of thousands of wide rows for events with many releases.
  39 |     rooms = {
  40 |         room.pk: room
  41 |         for room in Room.objects.filter(pk__in={slot.room_id for slot in slots})
  42 |     }
  43 |     submissions = {
  44 |         submission.pk: submission
  45 |         for submission in Submission.all_objects.filter(
  46 |             pk__in={slot.submission_id for slot in slots}
  47 |         ).with_sorted_speakers()
  48 |     }
  49 |     for submission in submissions.values():
  50 |         submission.event = event
  51 |     schedules_by_id = {schedule.pk: schedule for schedule in schedules}
  52 | 
  53 |     slots_by_schedule = defaultdict(list)
  54 |     for slot in slots:
  55 |         slot.room = rooms[slot.room_id]
  56 |         slot.submission = submissions[slot.submission_id]
  57 |         slot.schedule = schedules_by_id[slot.schedule_id]
  58 |         slots_by_schedule[slot.schedule_id].append(slot)
  59 |     for schedule in schedules:
  60 |         schedule.__dict__["scheduled_talks"] = slots_by_schedule.get(schedule.pk, [])
  61 | 
  62 |     return schedules[:limit] if limit else schedules
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def build_changelog(event, limit=None)`
- Đường dẫn import: `pretalx.schedule.domain.changelog`
- Hàm/phương thức được gọi: `Room.objects.filter`, `Submission.all_objects.filter`, `Submission.all_objects.filter(pk__in={slot.submission_id fo…`, `TalkSlot.objects.filter`, `defaultdict`, `enumerate`, `len`, `list`, `published_schedules`, `slots_by_schedule.get`, `slots_by_schedule[slot.schedule_id].append`, `submissions.values`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from collections import defaultdict`
  - `from pretalx.schedule.domain.queries.schedule import published_schedules`
  - `from pretalx.schedule.models import Room`
  - `from pretalx.schedule.models import TalkSlot`
  - `from pretalx.submission.models import Submission`
- Phụ thuộc môi trường: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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

### U048 `build_changelog`
`schedule/domain/changelog.py:11-62` · hàm · CC 15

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
