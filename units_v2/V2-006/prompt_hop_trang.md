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
- Mã unit: `V2-006`
- Tên unit: `WriteSessionMailForm.clean`
- Loại: `phương thức`
- Vị trí: `src/pretalx/mail/interfaces/forms/compose.py`, dòng `169`–`248`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 169 |     def clean(self):
 170 |         cleaned_data = super().clean()
 171 |         added_submissions = cleaned_data.get("submissions")
 172 |         added_speakers = cleaned_data.get("speakers")
 173 | 
 174 |         if not self.has_filters and not added_submissions and not added_speakers:
 175 |             raise forms.ValidationError(
 176 |                 _(
 177 |                     "Please select at least one filter or specific proposals/speakers as recipients."
 178 |                 )
 179 |             )
 180 | 
 181 |         if self.has_filters:
 182 |             submissions = self.filtered_submissions.select_related(
 183 |                 "track", "submission_type"
 184 |             ).with_sorted_speakers()
 185 |         else:
 186 |             submissions = self.event.submissions.none()
 187 | 
 188 |         if added_submissions:
 189 |             specific_submissions = (
 190 |                 self.event.submissions.filter(code__in=added_submissions)
 191 |                 .select_related("track", "submission_type")
 192 |                 .with_sorted_speakers()
 193 |             )
 194 |             submissions = submissions | specific_submissions
 195 | 
 196 |         current_schedule = self.event.current_schedule
 197 |         if current_schedule:
 198 |             submissions = submissions.prefetch_related(
 199 |                 Prefetch(
 200 |                     "slots",
 201 |                     queryset=current_schedule.talks.filter(
 202 |                         is_visible=True
 203 |                     ).select_related("room"),
 204 |                     to_attr="current_schedule_slots",
 205 |                 )
 206 |             )
 207 | 
 208 |         result = []
 209 |         for submission in submissions:
 210 |             submission.event = self.event
 211 |             slots = getattr(submission, "current_schedule_slots", None) or []
 212 |             if slots:
 213 |                 for slot in slots:
 214 |                     result.extend(
 215 |                         {"submission": submission, "slot": slot, "speaker": speaker}
 216 |                         for speaker in submission.sorted_speakers
 217 |                     )
 218 |             else:
 219 |                 result.extend(
 220 |                     {"submission": submission, "speaker": speaker}
 221 |                     for speaker in submission.sorted_speakers
 222 |                 )
 223 |         if added_speakers:
 224 |             result.extend({"speaker": speaker} for speaker in added_speakers)
 225 | 
 226 |         narrowing = cleaned_data.get("managed_recipients")
 227 |         match narrowing:
 228 |             case "exclude":
 229 |                 result = [entry for entry in result if entry["speaker"].user_id]
 230 |             case "only":
 231 |                 result = [entry for entry in result if not entry["speaker"].user_id]
 232 |         self._recipients = result
 233 | 
 234 |         seen = set()
 235 |         self.unreachable_recipients = []
 236 |         for entry in result:
 237 |             speaker = entry["speaker"]
 238 |             if speaker.pk not in seen and not speaker.effective_email:
 239 |                 self.unreachable_recipients.append(speaker)
 240 |             seen.add(speaker.pk)
 241 | 
 242 |         self.submissionless_placeholder_recipients = (
 243 |             self._submissionless_placeholder_recipients(cleaned_data, result)
 244 |         )
 245 |         self.account_link_placeholders, self.account_link_recipients = (
 246 |             self._account_link_warning(cleaned_data, result)
 247 |         )
 248 |         return cleaned_data
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 12 (Tổng nhánh C2: 24; N = 29, E = 40, V(G) = 13)

START → 1
1   L170–174: cleaned_data = super().clean() … if not self.has_filters and not added_submis…   đúng → 2   sai → 3
2   L175: raise forms.ValidationError(   → EXIT
3   L181: if self.has_filters:   đúng → 4   sai → 5
4   L182: submissions = self.filtered_submissions.select_related(   → 6
5   L186: submissions = self.event.submissions.none()   → 6
6   L188: if added_submissions:   đúng → 7   sai → 8
7   L189–194: specific_submissions = ( … submissions = submissions | specific_submiss…   → 8
8   L196–197: current_schedule = self.event.current_schedu… … if current_schedule:   sai → 10   đúng → 9
9   L198: submissions = submissions.prefetch_related(   → 10
10  L208: result = []   → 11
11  L209: for submission in submissions:   lặp → 12   thoát vòng lặp → 16
12  L210–212: submission.event = self.event … if slots:   đúng → 13   sai → 15
13  L213: for slot in slots:   thoát vòng lặp → 11   lặp → 14
14  L214: result.extend(   → 13
15  L219: result.extend(   → 11
16  L223: if added_speakers:   đúng → 17   sai → 18
17  L224: result.extend({"speaker": speaker} for speaker in added_speakers)   → 18
18  L226–228: narrowing = cleaned_data.get("managed_recipi… … case "exclude":   khớp → 19   không khớp → 20
19  L229: result = [entry for entry in result if entry["speaker"].user_id]   → 22
20  L230: case "only":   khớp → 21   không khớp → 22
21  L231: result = [entry for entry in result if not entry["speaker"].user_id]   → 22
22  L232–235: self._recipients = result … self.unreachable_recipients = []   → 23
23  L236: for entry in result:   lặp → 24   thoát vòng lặp → 27
24  L237–238: speaker = entry["speaker"] … if speaker.pk not in seen and not speaker.ef…   đúng → 25   sai → 26
25  L239: self.unreachable_recipients.append(speaker)   → 26
26  L240: seen.add(speaker.pk)   → 23
27  L242–248: self.submissionless_placeholder_recipients =… … return cleaned_data   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L174→L175 (Đúng)
  2. L174→L181 (Sai)
  3. L181→L182 (Đúng)
  4. L181→L186 (Sai)
  5. L188→L189 (Đúng)
  6. L188→L196 (Sai)
  7. L197→L198 (Đúng)
  8. L197→L208 (Sai)
  9. L209→L210 (lặp)
  10. L209→L223 (thoát vòng lặp)
  11. L212→L213 (Đúng)
  12. L212→L219 (Sai)
  13. L213→L209 (thoát vòng lặp)
  14. L213→L214 (lặp)
  15. L223→L224 (Đúng)
  16. L223→L226 (Sai)
  17. L228→L229 (khớp)
  18. L228→L230 (không khớp)
  19. L230→L231 (khớp)
  20. L230→L232 (không khớp)
  21. L236→L237 (lặp)
  22. L236→L242 (thoát vòng lặp)
  23. L238→L239 (Đúng)
  24. L238→L240 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_006_WriteSessionMailForm_clean.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.mail.interfaces.forms.compose`
- Chữ ký gọi: `def clean(self)`
- Phương thức của lớp `WriteSessionMailForm`
  - Hàm khởi tạo gốc: `def __init__(self, *args, event, filtered_submissions=None, has_filters=False, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.mail.interfaces.forms.compose import WriteSessionMailForm; WriteSessionMailForm.clean(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `2` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: truy cập CSDL qua ORM/transaction (thay bằng stub): Prefetch | phương thức lớp cha qua super() (thay bằng stub): super().clean | phương thức/thuộc tính của self/cls (đối tượng giả): self._submissionless_placeholder_recipients, self._account_link_warning, self.filtered_submissions.select_related('track', 'submissi…, self.event.submissions.none, self.event.submissions.filter(code__in=added_submissions).s…, self.unreachable_recipients.append, … (+2)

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
| `V2-006-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_006_WriteSessionMailForm_clean.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
