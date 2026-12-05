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
- Mã unit: `V2-247`
- Tên unit: `Command.build_cfp_stage`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/management/commands/create_test_event.py`, dòng `168`–`229`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 168 |     def build_cfp_stage(self):
 169 |         """Targeting 53-85 total submissions, with at least some speakers with
 170 |         double submissions and some with multiple speakers.
 171 | 
 172 |         Submissions are distributed across the submission timeline in a
 173 |         realistic fashion.
 174 |         """
 175 |         target_talk_submissions = self.fake.random_int(min=40, max=65)
 176 |         target_workshop_submissions = self.fake.random_int(min=13, max=20)
 177 |         total_submissions = target_talk_submissions + target_workshop_submissions
 178 |         target_speaker_count = self.fake.random_int(
 179 |             min=int(total_submissions / 1.8), max=int(total_submissions / 1.1)
 180 |         )
 181 |         speakers = [self.build_speaker() for _ in range(target_speaker_count)]
 182 |         for _ in range(total_submissions - target_speaker_count):
 183 |             speakers.append(random.choice(speakers))  # noqa: S311  -- test data
 184 | 
 185 |         max_submission_time = min(now(), self.event.cfp.deadline)
 186 |         submission_times = [
 187 |             self.fake.date_time_between_dates(
 188 |                 datetime_start=max_submission_time - dt.timedelta(days=20),
 189 |                 datetime_end=max_submission_time - dt.timedelta(days=7),
 190 |             )
 191 |             for _ in range(int(total_submissions / 10))
 192 |         ]
 193 |         submission_times.extend(
 194 |             self.fake.date_time_between_dates(
 195 |                 datetime_start=max_submission_time - dt.timedelta(days=7),
 196 |                 datetime_end=max_submission_time - dt.timedelta(days=3),
 197 |             )
 198 |             for _ in range(int(total_submissions / 20))
 199 |         )
 200 |         submission_times.extend(
 201 |             self.fake.date_time_between_dates(
 202 |                 datetime_start=max_submission_time - dt.timedelta(days=3),
 203 |                 datetime_end=max_submission_time - dt.timedelta(days=1),
 204 |             )
 205 |             for _ in range(int(total_submissions / 20))
 206 |         )
 207 |         while len(submission_times) < total_submissions:
 208 |             submission_times.append(
 209 |                 self.fake.date_time_between_dates(
 210 |                     datetime_start=max_submission_time - dt.timedelta(days=1),
 211 |                     datetime_end=max_submission_time,
 212 |                 )
 213 |             )
 214 |         talk = self.event.submission_types.get(name__iexact="talk")
 215 |         workshop = self.event.submission_types.get(name__iexact="workshop")
 216 |         submission_types = [workshop for _ in range(target_workshop_submissions)] + [
 217 |             talk for _ in range(target_talk_submissions)
 218 |         ]
 219 |         random.shuffle(submission_types)
 220 |         submissions = [
 221 |             self.build_submission(speaker, submission_type, submission_time)
 222 |             for speaker, submission_type, submission_time in zip(
 223 |                 speakers, submission_types, submission_times, strict=False
 224 |             )
 225 |         ]
 226 |         for _ in range(self.fake.random_int(min=5, max=15)):
 227 |             submission = random.choice(submissions)  # noqa: S311  -- test data
 228 |             speaker = random.choice(speakers)  # noqa: S311  -- test data
 229 |             submission.speakers.add(speaker)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 1 (Tổng nhánh C2: 2; N = 8, E = 8, V(G) = 2)

START → 1
1   L175–200: target_talk_submissions = self.fake.random_i… … submission_times.extend(   → 2
2   L207: while len(submission_times) < total_submissions:   đúng → 3   sai → 4
3   L208: submission_times.append(   → 2
4   L214–220: talk = self.event.submission_types.get(name_… … submissions = [   → 5
5   L226: for _ in range(self.fake.random_int(min=5, max=15)):   → EXIT
6   L229: submission.speakers.add(speaker)   → 5

Danh sách nhánh C2 cần phủ:
  1. L207→L208 (Đúng)
  2. L207→L214 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.management.commands.create_test_event`
- Chữ ký gọi: `def build_cfp_stage(self)`
- Phương thức của lớp `Command`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Thời gian hiện tại (cố định bằng @freeze_time)
- Driver gọi trực tiếp: `from pretalx.common.management.commands.create_test_event import Command; Command.build_cfp_stage(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `0` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: phương thức/thuộc tính của self/cls (đối tượng giả): self.fake.random_int, self.event.submission_types.get, self.build_speaker, self.fake.date_time_between_dates, self.build_submission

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
| `V2-247-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_247_Command_build_cfp_stage.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
