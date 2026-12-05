# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy thiết kế bộ test cho **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 theo phương pháp **kiểm thử luồng điều khiển (CFT)**, sao cho đạt **100% độ phủ nhánh C2**, rồi viết bộ test đó thành **mã nguồn `pytest`** chạy được trong thư mục `kiemthu_tests/Unit/bo_test_c2/`.

- Dự án: **pretalx** (viết bằng Python 3.13 và Django).
- Bộ test cần **kiểm tra đúng kết quả thực tế** của hàm (dùng câu lệnh `assert` hoặc `pytest.raises(...)`), không chỉ gọi hàm cho chạy qua dòng lệnh.

---

# 2. KHÁI NIỆM

- **CFG (đồ thị luồng điều khiển)**: sơ đồ các bước chạy của hàm.
  - Mỗi **node** (đánh số `1, 2, 3, ...`) là một đoạn lệnh chạy liền nhau hoặc một chỗ rẽ nhánh; mũi tên `→` nối các node theo thứ tự thực thi từ `START` tới `EXIT`.
- **Điểm rẽ nhánh**: câu lệnh nơi chương trình chọn hướng đi theo một điều kiện: `if`, `elif`, vòng lặp `for` / `while`, `match/case`.
  - Mỗi `if` / `elif` / `while` có **2 nhánh**: điều kiện `Đúng` (đi vào thân lệnh) và điều kiện `Sai` (bỏ qua thân lệnh).
  - Mỗi vòng `for` có **2 nhánh**: `lặp` (vào thân vòng lặp) và `thoát vòng lặp` (hết phần tử để lặp).
  - Mỗi `match/case` có **2 nhánh**: `khớp` và `không khớp`.
  - Điều kiện ghép trên cùng dòng `if` như `a and b`, `a or b` được công cụ đo phủ tính là **một** điểm rẽ nhánh (gồm nhánh `Đúng` và nhánh `Sai` của cả câu lệnh `if`).
- **Độ phức tạp vòng `V(G)`**:
  - `V(G) = E − N + 2P`, với `N` là tổng số khối trong đồ thị (tính cả `START` và `EXIT`), `E` là tổng số mũi tên nối, `P` là số phần tách rời (thường bằng `1`).
  - Khi đồ thị liền mạch: `V(G) = số điểm rẽ nhánh + 1`.
- **Độ phủ C2 (phủ nhánh)**: mọi nhánh của mọi điểm rẽ nhánh mà công cụ `coverage.py` đo được đều phải được chạy qua ít nhất 1 lần.
  - `C2 = số nhánh đã chạy qua / tổng số nhánh đo được × 100%`.
  - C2 chặt hơn C1 (chỉ yêu cầu mỗi câu lệnh chạy ít nhất 1 lần). Ví dụ `if x > 0: y = 1`: chỉ cần `x > 0` là đạt 100% C1, nhưng C2 cần thêm 1 test với `x <= 0` để đi qua nhánh `Sai`.
- **Test path (đường kiểm thử)**: một đường đi hoàn chỉnh trên CFG từ `START` tới `EXIT`, ghi rõ ở mỗi điểm rẽ nhánh đi theo nhánh nào (ví dụ: `node 1 (L365): Đúng → L371`).
- **Nhánh không thể đi tới**: nhánh mà không có dữ liệu đầu vào nào làm chương trình đi vào được (ví dụ hai điều kiện mâu thuẫn nhau). Nếu gặp phải ghi rõ lý do.
- **Quy tắc kiểm thử vòng lặp**:
  - **Vòng lặp có giới hạn số lần lặp `n`** (ví dụ `for` duyệt danh sách hoặc khoảng có cận trên `n`): kiểm thử với **0, 1, 2, một số ở giữa, `n - 1`, `n`** lần lặp (thêm `n + 1` nếu đầu vào cho phép vượt cận).
  - **Vòng lặp không có giới hạn cố định** (`while` lặp tới khi thỏa điều kiện): kiểm thử **0, 1, 2** lần lặp và **mỗi cách thoát vòng lặp** (`break`, `return`, điều kiện sai) ít nhất 1 lần.
  - Số lần lặp nào không thực hiện được phải ghi rõ lý do.
- **Quy định định dạng kiểu dữ liệu khi chọn giá trị đầu vào**:
  - `int`: số nguyên chuẩn, bước nhảy `±1`.
  - `float` / `Decimal`: trình bày **2 chữ số sau dấu phẩy**, bước nhảy cận ngưỡng `±0.01` (ví dụ `2.24`, `2.25`, `2.26`).
  - `str` / `list` / `set` / `dict`: kích thước nhỏ gọn (tối đa 5 phần tử trừ khi điều kiện đường đi bắt buộc lớn hơn), bước nhảy `±1` ký tự/phần tử.
  - `date`: `YYYY-MM-DD`, bước nhảy `±1 ngày`; `datetime`: `YYYY-MM-DD HH:MM:SS` (UTC, cố định bằng `@freeze_time`), bước nhảy `±1 giây`.
  - Chỉ chọn dữ liệu trên **các biến truyền vào / thuộc tính đầu vào**, không tự sửa trực tiếp biến cục bộ bên trong hàm.
- **Trường hợp `C2 = N/A` (hàm có quyết định nằm gọn trong một biểu thức)**:
  - Trong Python, các quyết định viết gọn trong một biểu thức (`a and b`, `a or b`, `x if c else y`, hoặc `for`/`if` trong biểu thức tạo danh sách/từ điển) không tạo mũi tên rẽ nhánh giữa hai dòng lệnh nên `coverage.py` báo `0 nhánh (C2 = N/A)`.
  - Với trường hợp này, mục 3.2 sẽ cung cấp **danh sách điều kiện con** để bạn thiết kế test sao cho mỗi điều kiện con đều nhận đủ hai kết quả (`Đúng`/`Sai` hoặc `lặp`/`thoát`).

---

# 3. ĐẦU VÀO

## 3.1. Unit cần test
- Mã unit: `U004`
- Tên unit: `build_widget_data`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/interfaces/widget.py`, dòng `9`–`145`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 10 (Tổng nhánh C2: 20; N = 24, E = 33, V(G) = 11)

START → 1
1   L16–19: talks = ( … if not include_blockers:   đúng → 2   sai → 3
2   L20: talks = talks.exclude(slot_type=SlotType.BLOCKER)   → 3
3   L21: if filter_updated:   đúng → 4   sai → 5
4   L22: talks = talks.filter(updated__gte=filter_updated)   → 5
5   L23–35: talks = ( … if show_signup:   đúng → 6   sai → 7
6   L36: talks = annotate_slot_signup_status(talks)   → 7
7   L37–51: talks = talks.order_by("start") … show_do_not_record = schedule.event.cfp.requ…   → 8
8   L52: for talk in talks:   thoát vòng lặp → 22   lặp → 9
9   L53: if talk.room:   đúng → 10   sai → 11
10  L54: rooms.add(talk.room)   → 11
11  L55: if talk.submission:   đúng → 12   sai → 21
12  L56: if not talk.submission.get_duration() and not (talk.start and talk.end):   đúng → 13   sai → 14
13  L57: continue   → 8
14  L58–80: tracks.add(talk.submission.track) … if all_talks:   đúng → 15   sai → 16
15  L81: talk_data["state"] = talk.submission.state   → 16
16  L82: if show_do_not_record:   đúng → 17   sai → 18
17  L83: talk_data["do_not_record"] = talk.submission.do_not_record   → 18
18  L84: if show_signup:   đúng → 19   sai → 20
19  L85: talk_data["signup_status"] = talk.signup_status   → 20
20  L86: result["talks"].append(talk_data)   → 8
21  L88: result["talks"].append(   → 8
22  L98–145: tracks.discard(None) … return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L19→L20 (Đúng)
  2. L19→L21 (Sai)
  3. L21→L22 (Đúng)
  4. L21→L23 (Sai)
  5. L35→L36 (Đúng)
  6. L35→L37 (Sai)
  7. L52→L53 (lặp)
  8. L52→L98 (thoát vòng lặp)
  9. L53→L54 (Đúng)
  10. L53→L55 (Sai)
  11. L55→L56 (Đúng)
  12. L55→L88 (Sai)
  13. L56→L57 (Đúng)
  14. L56→L58 (Sai)
  15. L80→L81 (Đúng)
  16. L80→L82 (Sai)
  17. L82→L83 (Đúng)
  18. L82→L84 (Sai)
  19. L84→L85 (Đúng)
  20. L84→L86 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U004_build_widget_data.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.interfaces.widget`
- Chữ ký gọi: `def build_widget_data(schedule, all_talks=False, filter_updated=None, all_rooms=False, include_blockers=False)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time); Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

---

# 4. YÊU CẦU ĐỐI VỚI BỘ TEST

1. **Phủ 100% nhánh C2**: mọi nhánh (đúng và sai / lặp và thoát) trong CFG ở mục 3.2 đều phải có ít nhất 1 test đi qua (nếu `C2 = N/A`, phủ hết các kết quả của từng điều kiện con).
2. **Dùng ít test nhất có thể**: một test nên đi qua nhiều nhánh chưa được phủ; có thể gom các trường hợp cùng cấu trúc bằng `@pytest.mark.parametrize`.
3. **Mỗi test ứng với một test path**: ghi rõ đường đi qua các node và các nhánh mà test đó phủ.
4. **Dữ liệu đầu vào rõ ràng, đúng định dạng kiểu dữ liệu và tái lập được**:
   - Tuân thủ quy định định dạng ở mục 2 (`int` bước `±1`, `float` 2 chữ số sau dấu phẩy bước `±0.01`, `date` `±1 ngày`, `datetime` `±1 giây`, tập hợp nhỏ gọn).
   - Nếu dùng thời gian hiện tại, cố định bằng `@freeze_time(...)` hoặc dùng độ lệch ngày cố định (`timedelta`).
   - Không phụ thuộc mạng, không đọc file ngoài dự kiến; nếu dùng số ngẫu nhiên phải đặt seed cố định.
5. **Kiểm tra kết quả trả về / ngoại lệ**: mỗi test phải có câu lệnh kiểm tra `assert` hoặc `pytest.raises(...)`.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc mã nguồn (mục 3.1) và CFG / bảng điều kiện (mục 3.2).
2. Liệt kê tất cả các nhánh cần phủ (hoặc các điều kiện con nếu `C2 = N/A`).
3. Chọn các test path từ `START` tới `EXIT` sao cho phủ hết mọi nhánh có thể đi tới.
4. Với mỗi test path: xác định điều kiện đường đi → chọn bộ `Input` cụ thể thỏa điều kiện đó → xác định `Expected Output (EO)`.
5. Viết code `pytest` hoàn chỉnh, kiểm tra lại từng nhánh ở mục 3.2 xem đã có test phủ hết chưa.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

**A. Test paths**

| Path | Đường đi (theo số node) | Các nhánh C2 / điều kiện đi qua |
|---|---|---|
| `P1` | `START → 1 → 2 → ... → EXIT` | `node 1 (L...): Đúng; ...` |

**B. Bộ test case**

| Test Case ID | Path | Input | Expected Output (EO) (`assert`) | Covered Branches / Conditions | Result |
|---|---|---|---|---|---|
| `U004-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U004_build_widget_data.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
