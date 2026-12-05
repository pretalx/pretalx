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
- Mã unit: `U028`
- Tên unit: `get_talk_warnings`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/warnings.py`, dòng `20`–`135` · Độ phức tạp (CC): `18`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
  20 | def get_talk_warnings(
  21 |     schedule,
  22 |     talk,
  23 |     with_speakers=True,
  24 |     room_avails=None,
  25 |     room_overlap_ids=None,
  26 |     speaker_overlaps_by_talk=None,
  27 | ) -> list:
  28 |     """A list of warnings that apply to this slot.
  29 | 
  30 |     Warnings are dictionaries with a ``type`` (``room`` or
  31 |     ``speaker``, for now) and a ``message`` fit for public display.
  32 |     This only considers availability based warnings.
  33 | 
  34 |     ``room_overlap_ids`` and ``speaker_overlaps_by_talk`` short-circuit
  35 |     the per-talk overlap queries when warnings are fetched in bulk.
  36 |     """
  37 |     if not talk.start or not talk.submission or not talk.room:
  38 |         return []
  39 |     warnings = []
  40 |     warnings.extend(_signup_capacity_warnings(talk))
  41 |     availability = talk.as_availability
  42 |     url = talk.submission.orga_urls.base
  43 |     if schedule.use_room_availabilities:
  44 |         if room_avails is None:
  45 |             room_avails = talk.room.full_availability
  46 |         if room_avails and not any(
  47 |             room_availability.contains(availability)
  48 |             for room_availability in room_avails
  49 |         ):
  50 |             warnings.append(
  51 |                 {
  52 |                     "type": "room",
  53 |                     "message": str(
  54 |                         _("Room {room_name} is not available at the scheduled time.")
  55 |                     ).format(
  56 |                         room_name=f"{phrases.base.quotation_open}{talk.room.name}{phrases.base.quotation_close}"
  57 |                     ),
  58 |                     "url": url,
  59 |                 }
  60 |             )
  61 |     if room_overlap_ids is not None:
  62 |         overlaps = talk.pk in room_overlap_ids
  63 |     else:
  64 |         overlaps = (
  65 |             TalkSlot.objects.filter(
  66 |                 schedule=schedule,
  67 |                 room=talk.room,
  68 |                 start__lt=talk.real_end,
  69 |                 end__gt=talk.start,
  70 |             )
  71 |             .exclude(pk=talk.pk)
  72 |             .exists()
  73 |         )
  74 |     if overlaps:
  75 |         warnings.append(
  76 |             {
  77 |                 "type": "room_overlap",
  78 |                 "message": _(
  79 |                     "Another session in the same room overlaps with this one."
  80 |                 ),
  81 |                 "url": url,
  82 |             }
  83 |         )
  84 | 
  85 |     for speaker in talk.submission.sorted_speakers:
  86 |         if with_speakers:
  87 |             speaker_avails = speaker.full_availability
  88 |             if speaker_avails and not any(
  89 |                 speaker_availability.contains(availability)
  90 |                 for speaker_availability in speaker_avails
  91 |             ):
  92 |                 warnings.append(
  93 |                     {
  94 |                         "type": "speaker",
  95 |                         "speaker": {
  96 |                             "name": speaker.get_display_name(),
  97 |                             "code": speaker.code,
  98 |                         },
  99 |                         "message": str(
 100 |                             _("{speaker} is not available at the scheduled time.")
 101 |                         ).format(speaker=speaker.get_display_name()),
 102 |                         "url": url,
 103 |                     }
 104 |                 )
 105 |         if speaker_overlaps_by_talk is not None:
 106 |             overlaps = speaker.pk in speaker_overlaps_by_talk.get(talk.pk, ())
 107 |         else:
 108 |             overlaps = (
 109 |                 TalkSlot.objects.filter(
 110 |                     schedule=schedule,
 111 |                     submission__speakers=speaker,
 112 |                     start__lt=talk.real_end,
 113 |                     end__gt=talk.start,
 114 |                 )
 115 |                 .exclude(pk=talk.pk)
 116 |                 .exists()
 117 |             )
 118 |         if overlaps:
 119 |             warnings.append(
 120 |                 {
 121 |                     "type": "speaker",
 122 |                     "speaker": {
 123 |                         "name": speaker.get_display_name(),
 124 |                         "code": speaker.code,
 125 |                     },
 126 |                     "message": str(
 127 |                         _(
 128 |                             "{speaker} is scheduled for another session at the same time."
 129 |                         )
 130 |                     ).format(speaker=speaker.get_display_name()),
 131 |                     "url": url,
 132 |                 }
 133 |             )
 134 | 
 135 |     return warnings
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_talk_warnings(schedule, talk, with_speakers=True, room_avails=None, room_overlap_ids=None, speaker_overlaps_by_talk=None) -> list`
- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Hàm/phương thức được gọi: `TalkSlot.objects.filter`, `TalkSlot.objects.filter(schedule=schedule, room=talk.room, …`, `TalkSlot.objects.filter(schedule=schedule, submission__spea…`, `_`, `_signup_capacity_warnings`, `any`, `room_availability.contains`, `speaker.get_display_name`, `speaker_availability.contains`, `speaker_overlaps_by_talk.get`, `str`, `str(_('Room {room_name} is not available at the scheduled t…`, `str(_('{speaker} is not available at the scheduled time.'))…`, `str(_('{speaker} is scheduled for another session at the sa…`, `warnings.append`, `warnings.extend`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from django.utils.translation import gettext_lazy as _`
  - `from pretalx.common.text.phrases import phrases`
  - `from pretalx.schedule.models import TalkSlot`
- Phụ thuộc môi trường: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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

### U028 `get_talk_warnings`
`schedule/domain/warnings.py:20-135` · hàm · CC 18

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
