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
- Mã unit: `U100`
- Tên unit: `get_all_talk_warnings`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/warnings.py`, dòng `171`–`236`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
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

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 6 (Tổng nhánh C2: 12; N = 17, E = 22, V(G) = 7)

START → 1
1   L172–188: show_signup_warnings = schedule.event.get_fe… … if show_signup_warnings:   đúng → 2   sai → 3
2   L189: talks = annotate_slot_requires_signup(talks)   → 3
3   L190: if filter_updated:   đúng → 4   sai → 5
4   L191: talks = talks.filter(updated__gte=filter_updated)   → 5
5   L192–203: with_speakers = schedule.event.cfp.request_a… … if talk_list:   sai → 10   đúng → 6
6   L204–214: is_full_scan = not filter_updated … if is_full_scan:   đúng → 7   sai → 8
7   L215: extra_slots_qs = extra_slots_qs.filter(submission__isnull=True)   → 9
8   L217: extra_slots_qs = extra_slots_qs.exclude(pk__in=subset_pks)   → 9
9   L218–219: scan_set = talk_list + list(extra_slots_qs) … room_overlap_ids, speaker_overlaps_by_talk =…   → 11
10  L223: room_overlap_ids, speaker_overlaps_by_talk = set(), {}   → 11
11  L224: result = {}   → 12
12  L225: for talk in talk_list:   lặp → 13   thoát vòng lặp → 15
13  L226–234: talk_warnings = get_talk_warnings( … if talk_warnings:   sai → 12   đúng → 14
14  L235: result[talk] = talk_warnings   → 12
15  L236: return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L188→L189 (Đúng)
  2. L188→L190 (Sai)
  3. L190→L191 (Đúng)
  4. L190→L192 (Sai)
  5. L203→L204 (Đúng)
  6. L203→L223 (Sai)
  7. L214→L215 (Đúng)
  8. L214→L217 (Sai)
  9. L225→L226 (lặp)
  10. L225→L236 (thoát vòng lặp)
  11. L234→L225 (Sai)
  12. L234→L235 (Đúng)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U100_get_all_talk_warnings.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.domain.warnings`
- Chữ ký gọi: `def get_all_talk_warnings(schedule, ids=None, filter_updated=None)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cấu hình / cờ tính năng của sự kiện; Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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
| `U100-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U100_get_all_talk_warnings.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
