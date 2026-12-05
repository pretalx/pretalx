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
- Mã unit: `U049`
- Tên unit: `set_submission_state`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/submission.py`, dòng `190`–`265`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 190 | def set_submission_state(
 191 |     submission, new_state, *, person=None, orga=False, from_pending=False
 192 | ):
 193 |     """Transition a submission to ``new_state`` and persist.
 194 | 
 195 |     Handles the full lifecycle of a state change, including
 196 |     - ``before_submission_state_change`` veto signal (except for DRAFTs)
 197 |     - data handling, e.g. clearing ``is_featured`` in rejection states
 198 |     - database write
 199 |     - slot reconciliation
 200 |     - logging
 201 |     - state change email generation
 202 |     - ``submission_state_change`` signal
 203 | 
 204 |     When the old state and the new state are the same, none of this applies
 205 |     and only the pending state is cleared.
 206 |     """
 207 |     previous = submission.state
 208 |     if previous == new_state:
 209 |         set_pending_state(submission, None)
 210 |         return
 211 | 
 212 |     is_initial_submit = new_state == SubmissionStates.SUBMITTED and previous in (
 213 |         None,
 214 |         SubmissionStates.DRAFT,
 215 |     )
 216 |     if not is_initial_submit:
 217 |         responses = before_submission_state_change.send_robust(
 218 |             submission.event, submission=submission, new_state=new_state, user=person
 219 |         )
 220 |         exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
 221 |         if exceptions:
 222 |             raise exceptions[0]
 223 | 
 224 |     submission.state = new_state
 225 |     submission.pending_state = None
 226 |     update_fields = ["state", "pending_state"]
 227 |     if new_state in (
 228 |         SubmissionStates.REJECTED,
 229 |         SubmissionStates.CANCELED,
 230 |         SubmissionStates.WITHDRAWN,
 231 |     ):
 232 |         submission.is_featured = False
 233 |         update_fields.append("is_featured")
 234 | 
 235 |     submission.save(update_fields=update_fields)
 236 |     update_talk_slots(submission)
 237 |     if (
 238 |         previous in SubmissionStates.accepted_states
 239 |         or new_state in SubmissionStates.accepted_states
 240 |     ):
 241 |         transaction.on_commit(
 242 |             lambda: invalidate_unreleased_schedule_changes(submission.event)
 243 |         )
 244 | 
 245 |     if not is_initial_submit:
 246 |         submission.log_action(
 247 |             SubmissionStates.log_actions[new_state],
 248 |             person=person,
 249 |             orga=orga,
 250 |             data={"previous": previous, "from_pending": from_pending},
 251 |         )
 252 |         # Acceptance / rejection generates a decision mail. Un-confirming
 253 |         # (CONFIRMED → ACCEPTED) skips it; the speaker already got that mail.
 254 |         if new_state == SubmissionStates.REJECTED or (
 255 |             new_state == SubmissionStates.ACCEPTED
 256 |             and previous != SubmissionStates.CONFIRMED
 257 |         ):
 258 |             send_state_mail(submission)
 259 | 
 260 |     submission_state_change.send_robust(
 261 |         submission.event,
 262 |         submission=submission,
 263 |         old_state=previous if previous != SubmissionStates.DRAFT else None,
 264 |         user=person,
 265 |     )
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 7 (Tổng nhánh C2: 14; N = 15, E = 21, V(G) = 8)

START → 1
1   L207–208: previous = submission.state … if previous == new_state:   đúng → 2   sai → 3
2   L209–210: set_pending_state(submission, None) … return   → EXIT
3   L212–216: is_initial_submit = new_state == SubmissionS… … if not is_initial_submit:   đúng → 4   sai → 6
4   L217–221: responses = before_submission_state_change.s… … if exceptions:   đúng → 5   sai → 6
5   L222: raise exceptions[0]   → EXIT
6   L224–227: submission.state = new_state … if new_state in (   đúng → 7   sai → 8
7   L232–233: submission.is_featured = False … update_fields.append("is_featured")   → 8
8   L235–237: submission.save(update_fields=update_fields) … if (   sai → 10   đúng → 9
9   L241: transaction.on_commit(   → 10
10  L245: if not is_initial_submit:   đúng → 11   sai → 13
11  L246–254: submission.log_action( … if new_state == SubmissionStates.REJECTED or…   đúng → 12   sai → 13
12  L258: send_state_mail(submission)   → 13
13  L260: submission_state_change.send_robust(   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L208→L209 (Đúng)
  2. L208→L212 (Sai)
  3. L216→L217 (Đúng)
  4. L216→L224 (Sai)
  5. L221→L222 (Đúng)
  6. L221→L224 (Sai)
  7. L227→L232 (Đúng)
  8. L227→L235 (Sai)
  9. L237→L241 (Đúng)
  10. L237→L245 (Sai)
  11. L245→L246 (Đúng)
  12. L245→L260 (Sai)
  13. L254→L258 (Đúng)
  14. L254→L260 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U049_set_submission_state.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.submission.domain.submission`
- Chữ ký gọi: `def set_submission_state(submission, new_state, *, person=None, orga=False, from_pending=False)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)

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
| `U049-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U049_set_submission_state.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
