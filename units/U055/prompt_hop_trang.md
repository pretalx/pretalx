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
- Mã unit: `U055`
- Tên unit: `ReviewDashboard.post`
- Loại: `phương thức`
- Vị trí: `src/pretalx/orga/views/review.py`, dòng `143`–`212`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 142 |     @transaction.atomic
 143 |     def post(self, request, *args, **kwargs):
 144 |         total = {"accept": 0, "reject": 0, "error": 0}
 145 |         pending = self.get_pending(request)
 146 |         unmailed_speakers = {}
 147 |         target_states = {
 148 |             "accept": SubmissionStates.ACCEPTED,
 149 |             "reject": SubmissionStates.REJECTED,
 150 |         }
 151 |         for key, value in request.POST.items():
 152 |             if not key.startswith("s-") or value not in target_states:
 153 |                 continue
 154 |             code = key.removeprefix("s-")
 155 |             try:
 156 |                 submission = (
 157 |                     request.event.submissions.filter(state=SubmissionStates.SUBMITTED)
 158 |                     .with_display_data()
 159 |                     .with_sorted_speakers()
 160 |                     .get(code=code)
 161 |                 )
 162 |             except (Submission.DoesNotExist, ValueError):
 163 |                 total["error"] += 1
 164 |                 continue
 165 |             if not request.user.has_perm(
 166 |                 "submission.accept_or_reject_submission", submission
 167 |             ):
 168 |                 total["error"] += 1
 169 |                 continue
 170 |             if pending:
 171 |                 set_pending_state(submission, target_states[value])
 172 |             else:
 173 |                 set_submission_state(
 174 |                     submission, target_states[value], person=request.user, orga=True
 175 |                 )
 176 |                 for speaker in submission.speakers.all():
 177 |                     if not speaker.user_id:
 178 |                         unmailed_speakers.setdefault(speaker.pk, speaker)
 179 |             total[value] += 1
 180 |         if unmailed_speakers:
 181 |             messages.warning(
 182 |                 request,
 183 |                 str(
 184 |                     _(
 185 |                         "The following speakers have no account and were not emailed automatically: {names}"
 186 |                     )
 187 |                 ).format(
 188 |                     names=", ".join(
 189 |                         speaker.get_display_name()
 190 |                         for speaker in unmailed_speakers.values()
 191 |                     )
 192 |                 ),
 193 |             )
 194 |         if total["accept"] or total["reject"]:
 195 |             msg = str(
 196 |                 _(
 197 |                     "Success! {accepted} proposals were accepted, {rejected} proposals were rejected."
 198 |                 )
 199 |             ).format(accepted=total["accept"], rejected=total["reject"])
 200 |             if total["error"]:
 201 |                 msg += " " + str(
 202 |                     _("We were unable to change the state of {count} proposals.")
 203 |                 ).format(count=total["error"])
 204 |             messages.success(request, msg)
 205 |         else:
 206 |             messages.error(
 207 |                 request,
 208 |                 str(
 209 |                     _("We were unable to change the state of all {count} proposals.")
 210 |                 ).format(count=total["error"]),
 211 |             )
 212 |         return super().get(request, *args, **kwargs)
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 24, E = 32, V(G) = 10)

START → 1
1   L144–147: total = {"accept": 0, "reject": 0, "error": … … target_states = {   → 2
2   L151: for key, value in request.POST.items():   thoát vòng lặp → 15   lặp → 3
3   L152: if not key.startswith("s-") or value not in target_states:   đúng → 4   sai → 5
4   L153: continue   → 2
5   L154–165: code = key.removeprefix("s-") … if not request.user.has_perm(   đúng → 7   sai → 8
6   L162–164: except (Submission.DoesNotExist, ValueError): … continue   → 2
7   L168–169: total["error"] += 1 … continue   → 2
8   L170: if pending:   sai → 10   đúng → 9
9   L171: set_pending_state(submission, target_states[value])   → 14
10  L173: set_submission_state(   → 11
11  L176: for speaker in submission.speakers.all():   lặp → 12   thoát vòng lặp → 14
12  L177: if not speaker.user_id:   sai → 11   đúng → 13
13  L178: unmailed_speakers.setdefault(speaker.pk, speaker)   → 11
14  L179: total[value] += 1   → 2
15  L180: if unmailed_speakers:   đúng → 16   sai → 17
16  L181: messages.warning(   → 17
17  L194: if total["accept"] or total["reject"]:   đúng → 18   sai → 21
18  L195–200: msg = str( … if total["error"]:   đúng → 19   sai → 20
19  L201: msg += " " + str(   → 20
20  L204: messages.success(request, msg)   → 22
21  L206: messages.error(   → 22
22  L212: return super().get(request, *args, **kwargs)   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L151→L152 (lặp)
  2. L151→L180 (thoát vòng lặp)
  3. L152→L153 (Đúng)
  4. L152→L154 (Sai)
  5. L165→L168 (Đúng)
  6. L165→L170 (Sai)
  7. L170→L171 (Đúng)
  8. L170→L173 (Sai)
  9. L176→L177 (lặp)
  10. L176→L179 (thoát vòng lặp)
  11. L177→L176 (Sai)
  12. L177→L178 (Đúng)
  13. L180→L181 (Đúng)
  14. L180→L194 (Sai)
  15. L194→L195 (Đúng)
  16. L194→L206 (Sai)
  17. L200→L201 (Đúng)
  18. L200→L204 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U055_ReviewDashboard_post.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.orga.views.review`
- Chữ ký gọi: `def post(self, request, *args, **kwargs)`
- Phương thức của lớp `ReviewDashboard`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db); Đối tượng HTTP request (có thể tạo bằng make_request)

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
| `U055-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U055_ReviewDashboard_post.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
