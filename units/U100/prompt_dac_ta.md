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
- Mã unit: `U100`
- Tên unit: `get_all_talk_warnings`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/warnings.py`, dòng `171`–`236` · Độ phức tạp (CC): `11`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
```python
 171 | def get_all_talk_warnings(schedule, ids=None, filter_updated=None):
 172 |     show_signup_warnings = schedule.event.get_feature_flag("attendee_signup")
 173 |     talks = (
 174 |         schedule.talks.filter(
 175 |             submission__isnull=False, start__isnull=False, room__isnull=False
 176 |         )
 177 |         .select_related(
 178 |             "submission",
 179 |             "submission__submission_type",
 180 |             "submission__track",
 181 |             "room",
 182 |             "submission__event",
 183 |             "schedule__event",
 184 |         )
 185 |         .with_sorted_speakers()
 186 |         .prefetch_related("submission__speakers__availabilities")
 187 |     )
 188 |     if show_signup_warnings:
 189 |         talks = annotate_slot_requires_signup(talks)
 190 |     if filter_updated:
 191 |         talks = talks.filter(updated__gte=filter_updated)
 192 |     with_speakers = schedule.event.cfp.request_availabilities
 193 |     room_avails = defaultdict(
 194 |         list,
 195 |         {
 196 |             room.pk: room.full_availability
 197 |             for room in schedule.event.rooms.visible().prefetch_related(
 198 |                 "availabilities"
 199 |             )
 200 |         },
 201 |     )
 202 |     talk_list = list(talks)
 203 |     if talk_list:
 204 |         is_full_scan = not filter_updated
 205 |         subset_pks = None if is_full_scan else {t.pk for t in talk_list}
 206 |         # Pull extra slots so overlaps against them are detected: breaks
 207 |         # (no submission, excluded from ``talks``) for the full scan, every
 208 |         # other scheduled slot for subset mode.
 209 |         extra_slots_qs = (
 210 |             schedule.talks.filter(start__isnull=False, room__isnull=False)
 211 |             .select_related("submission", "submission__submission_type")
 212 |             .with_sorted_speakers()
 213 |         )
 214 |         if is_full_scan:
 215 |             extra_slots_qs = extra_slots_qs.filter(submission__isnull=True)
 216 |         else:
 217 |             extra_slots_qs = extra_slots_qs.exclude(pk__in=subset_pks)
 218 |         scan_set = talk_list + list(extra_slots_qs)
 219 |         room_overlap_ids, speaker_overlaps_by_talk = _compute_overlap_maps(
 220 |             scan_set, subset_pks=subset_pks
 221 |         )
 222 |     else:
 223 |         room_overlap_ids, speaker_overlaps_by_talk = set(), {}
 224 |     result = {}
 225 |     for talk in talk_list:
 226 |         talk_warnings = get_talk_warnings(
 227 |             schedule,
 228 |             talk=talk,
 229 |             with_speakers=with_speakers,
 230 |             room_avails=room_avails.get(talk.room_id) if talk.room_id else None,
 231 |             room_overlap_ids=room_overlap_ids,
 232 |             speaker_overlaps_by_talk=speaker_overlaps_by_talk,
 233 |         )
 234 |         if talk_warnings:
 235 |             result[talk] = talk_warnings
 236 |     return result
```

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def get_all_talk_warnings(schedule, ids=None, filter_updated=None)`
- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Hàm/phương thức được gọi: `_compute_overlap_maps`, `annotate_slot_requires_signup`, `defaultdict`, `extra_slots_qs.exclude`, `extra_slots_qs.filter`, `get_talk_warnings`, `list`, `room_avails.get`, `schedule.event.get_feature_flag`, `schedule.event.rooms.visible`, `schedule.event.rooms.visible().prefetch_related`, `schedule.talks.filter`, `schedule.talks.filter(start__isnull=False, room__isnull=Fal…`, `schedule.talks.filter(submission__isnull=False, start__isnu…`, `set`, `talks.filter`
- Import liên quan trực tiếp trong tệp nguồn:
  - `from collections import defaultdict`
  - `from pretalx.submission.domain.queries.submission import annotate_slot_requires_signup`
- Phụ thuộc môi trường: Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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

### U100 `get_all_talk_warnings`
`schedule/domain/warnings.py:171-236` · hàm · CC 11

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
