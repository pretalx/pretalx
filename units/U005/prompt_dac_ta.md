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
- Mã unit: `U005`
- Tên unit: `_deserialize_changes`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/changes.py`, dòng `63`–`163` · Độ phức tạp (CC): `28`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  63 | def _deserialize_changes(serialized: dict, event) -> dict:
  64 |     submission_codes = set()
  65 |     slot_ids = set()
  66 |     room_ids = set()
  67 | 
  68 |     for item in serialized["new_talks"] + serialized["canceled_talks"]:
  69 |         if item["submission_code"]:
  70 |             submission_codes.add(item["submission_code"])
  71 |         slot_ids.add(item["id"])
  72 | 
  73 |     for item in serialized["moved_talks"]:
  74 |         if item["submission_code"]:
  75 |             submission_codes.add(item["submission_code"])
  76 |         if item["new_slot_id"]:
  77 |             slot_ids.add(item["new_slot_id"])
  78 |         if item.get("new_room"):
  79 |             room_ids.add(item["new_room"])
  80 |         if item.get("old_room"):
  81 |             room_ids.add(item["old_room"])
  82 | 
  83 |     submissions_by_code = {}
  84 |     if submission_codes:
  85 |         submissions_by_code = {
  86 |             sub.code: sub
  87 |             for sub in Submission.objects.filter(code__in=submission_codes, event=event)
  88 |             .select_related("event")
  89 |             .with_sorted_speakers()
  90 |         }
  91 | 
  92 |     slots_by_id = {}
  93 |     if slot_ids:
  94 |         slots_by_id = {
  95 |             slot.id: slot
  96 |             for slot in TalkSlot.objects.filter(id__in=slot_ids).select_related(
  97 |                 "submission", "room", "schedule"
  98 |             )
  99 |         }
 100 | 
 101 |     rooms_by_id = {}
 102 |     if room_ids:
 103 |         rooms_by_id = {
 104 |             room.id: room for room in Room.objects.filter(id__in=room_ids, event=event)
 105 |         }
 106 | 
 107 |     changes = {
 108 |         "count": serialized["count"],
 109 |         "action": serialized["action"],
 110 |         "new_talks": [],
 111 |         "canceled_talks": [],
 112 |         "moved_talks": [],
 113 |     }
 114 | 
 115 |     for item in serialized["new_talks"]:
 116 |         slot = slots_by_id.get(item["id"])
 117 |         if slot:
 118 |             submission = submissions_by_code.get(item["submission_code"])
 119 |             if submission:
 120 |                 slot.submission = submission
 121 |             changes["new_talks"].append(slot)
 122 | 
 123 |     for item in serialized["canceled_talks"]:
 124 |         slot = slots_by_id.get(item["id"])
 125 |         if slot:
 126 |             submission = submissions_by_code.get(item["submission_code"])
 127 |             if submission:
 128 |                 slot.submission = submission
 129 |             changes["canceled_talks"].append(slot)
 130 | 
 131 |     for item in serialized["moved_talks"]:
 132 |         submission = (
 133 |             submissions_by_code.get(item["submission_code"])
 134 |             if item["submission_code"]
 135 |             else None
 136 |         )
 137 |         new_slot = slots_by_id.get(item["new_slot_id"]) if item["new_slot_id"] else None
 138 | 
 139 |         if submission:
 140 |             old_room = None
 141 |             new_room = None
 142 |             if item.get("new_room"):
 143 |                 new_room = rooms_by_id.get(item["new_room"])
 144 |             if item.get("old_room"):
 145 |                 old_room = rooms_by_id.get(item["old_room"])
 146 | 
 147 |             changes["moved_talks"].append(
 148 |                 {
 149 |                     "submission": submission,
 150 |                     "old_start": (
 151 |                         parse_datetime(item["old_start"]) if item["old_start"] else None
 152 |                     ),
 153 |                     "new_start": (
 154 |                         parse_datetime(item["new_start"]) if item["new_start"] else None
 155 |                     ),
 156 |                     "old_room": old_room,
 157 |                     "new_room": new_room,
 158 |                     "new_info": item["new_info"],
 159 |                     "new_slot": new_slot,
 160 |                 }
 161 |             )
 162 | 
 163 |     return changes
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _deserialize_changes(serialized: dict, event) -> dict`
- Đường dẫn import: `pretalx.schedule.domain.changes`
- Hàm/phương thức được gọi: `Room.objects.filter`, `Submission.objects.filter`, `Submission.objects.filter(code__in=submission_codes, event=…`, `TalkSlot.objects.filter`, `TalkSlot.objects.filter(id__in=slot_ids).select_related`, `changes['canceled_talks'].append`, `changes['moved_talks'].append`, `changes['new_talks'].append`, `item.get`, `parse_datetime`, `room_ids.add`, `rooms_by_id.get`, `set`, `slot_ids.add`, `slots_by_id.get`, `submission_codes.add`, `submissions_by_code.get`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.dateparse import parse_datetime`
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

### U005 `_deserialize_changes`
`schedule/domain/changes.py:63-163` · hàm · CC 28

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
