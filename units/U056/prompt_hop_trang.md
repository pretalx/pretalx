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
- Mã unit: `U056`
- Tên unit: `calculate_schedule_changes`
- Loại: `hàm`
- Vị trí: `src/pretalx/schedule/domain/changes.py`, dòng `166`–`243`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 166 | def calculate_schedule_changes(schedule) -> dict:
 167 |     result = {
 168 |         "count": 0,
 169 |         "action": "update",
 170 |         "new_talks": [],
 171 |         "canceled_talks": [],
 172 |         "moved_talks": [],
 173 |     }
 174 | 
 175 |     if not schedule.previous_schedule:
 176 |         result["action"] = "create"
 177 |         return result
 178 | 
 179 |     class Slot(NamedTuple):
 180 |         submission: object
 181 |         room: object
 182 |         local_start: object
 183 | 
 184 |     old_slots = {
 185 |         Slot(slot.submission, slot.room, slot.local_start): slot
 186 |         for slot in schedule.previous_schedule.scheduled_talks
 187 |     }
 188 |     new_slots = {
 189 |         Slot(slot.submission, slot.room, slot.local_start): slot
 190 |         for slot in schedule.scheduled_talks
 191 |     }
 192 | 
 193 |     old_slot_set = set(old_slots.keys())
 194 |     new_slot_set = set(new_slots.keys())
 195 |     old_submissions = {slot.submission for slot in old_slots}
 196 |     new_submissions = {slot.submission for slot in new_slots}
 197 |     handled_submissions = set()
 198 |     new_by_submission = defaultdict(list)
 199 |     old_by_submission = defaultdict(list)
 200 | 
 201 |     for slot in new_slot_set:
 202 |         new_by_submission[slot.submission].append(new_slots[slot])
 203 |     for slot in old_slot_set:
 204 |         old_by_submission[slot.submission].append(old_slots[slot])
 205 | 
 206 |     moved_or_missing = old_slot_set - new_slot_set - {None}
 207 |     moved_or_new = new_slot_set - old_slot_set - {None}
 208 | 
 209 |     for entry in moved_or_missing:
 210 |         if entry.submission in handled_submissions:
 211 |             continue
 212 |         if entry.submission not in new_submissions:
 213 |             result["canceled_talks"] += old_by_submission[entry.submission]
 214 |         else:
 215 |             new, canceled, moved = _handle_submission_move(
 216 |                 entry.submission, old_slots, new_slots
 217 |             )
 218 |             result["new_talks"] += new
 219 |             result["canceled_talks"] += canceled
 220 |             result["moved_talks"] += moved
 221 |         handled_submissions.add(entry.submission)
 222 | 
 223 |     for entry in moved_or_new:
 224 |         if entry.submission in handled_submissions:
 225 |             continue
 226 |         if entry.submission not in old_submissions:
 227 |             result["new_talks"] += new_by_submission[entry.submission]
 228 |         else:
 229 |             new, canceled, moved = _handle_submission_move(
 230 |                 entry.submission, old_slots, new_slots
 231 |             )
 232 |             result["new_talks"] += new
 233 |             result["canceled_talks"] += canceled
 234 |             result["moved_talks"] += moved
 235 |         handled_submissions.add(entry.submission)
 236 | 
 237 |     result["count"] = (
 238 |         len(result["new_talks"])
 239 |         + len(result["canceled_talks"])
 240 |         + len(result["moved_talks"])
 241 |     )
 242 | 
 243 |     return result
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 26, E = 34, V(G) = 10)

START → 1
1   L167–175: result = { … if not schedule.previous_schedule:   đúng → 2   sai → 3
2   L176–177: result["action"] = "create" … return result   → EXIT
3   L179–199: class Slot(NamedTuple): … old_by_submission = defaultdict(list)   → 5
4   L180–182: submission: object … local_start: object   → EXIT
5   L201: for slot in new_slot_set:   lặp → 6   thoát vòng lặp → 7
6   L202: new_by_submission[slot.submission].append(new_slots[slot])   → 5
7   L203: for slot in old_slot_set:   lặp → 8   thoát vòng lặp → 9
8   L204: old_by_submission[slot.submission].append(old_slots[slot])   → 7
9   L206–207: moved_or_missing = old_slot_set - new_slot_s… … moved_or_new = new_slot_set - old_slot_set -…   → 10
10  L209: for entry in moved_or_missing:   lặp → 11   thoát vòng lặp → 17
11  L210: if entry.submission in handled_submissions:   đúng → 12   sai → 13
12  L211: continue   → 10
13  L212: if entry.submission not in new_submissions:   đúng → 14   sai → 15
14  L213: result["canceled_talks"] += old_by_submission[entry.submission]   → 16
15  L215–220: new, canceled, moved = _handle_submission_mo… … result["moved_talks"] += moved   → 16
16  L221: handled_submissions.add(entry.submission)   → 10
17  L223: for entry in moved_or_new:   lặp → 18   thoát vòng lặp → 24
18  L224: if entry.submission in handled_submissions:   đúng → 19   sai → 20
19  L225: continue   → 17
20  L226: if entry.submission not in old_submissions:   đúng → 21   sai → 22
21  L227: result["new_talks"] += new_by_submission[entry.submission]   → 23
22  L229–234: new, canceled, moved = _handle_submission_mo… … result["moved_talks"] += moved   → 23
23  L235: handled_submissions.add(entry.submission)   → 17
24  L237–243: result["count"] = ( … return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L175→L176 (Đúng)
  2. L175→L179 (Sai)
  3. L201→L202 (lặp)
  4. L201→L203 (thoát vòng lặp)
  5. L203→L204 (lặp)
  6. L203→L206 (thoát vòng lặp)
  7. L209→L210 (lặp)
  8. L209→L223 (thoát vòng lặp)
  9. L210→L211 (Đúng)
  10. L210→L212 (Sai)
  11. L212→L213 (Đúng)
  12. L212→L215 (Sai)
  13. L223→L224 (lặp)
  14. L223→L237 (thoát vòng lặp)
  15. L224→L225 (Đúng)
  16. L224→L226 (Sai)
  17. L226→L227 (Đúng)
  18. L226→L229 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U056_calculate_schedule_changes.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.schedule.domain.changes`
- Chữ ký gọi: `def calculate_schedule_changes(schedule) -> dict`
- Có thể truyền dữ liệu Python trực tiếp hoặc đối tượng nhẹ (`SimpleNamespace`, `MagicMock`) mà không cần DB.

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
| `U056-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U056_calculate_schedule_changes.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
