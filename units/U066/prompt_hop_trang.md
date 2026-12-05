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
- Mã unit: `U066`
- Tên unit: `create_submission`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/submission.py`, dòng `36`–`103`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  36 | def create_submission(
  37 |     *,
  38 |     submission,
  39 |     user,
  40 |     orga=False,
  41 |     speakers=(),
  42 |     tags=(),
  43 |     invite_addresses=(),
  44 |     send_initial_mails=False,
  45 | ):
  46 |     """Persist a new Submission and apply create-time side effects.
  47 | 
  48 |     ``user`` is the creator (for log attribution); ``orga=True`` marks the
  49 |     creation as an organiser action in the log.
  50 |     ``invite_addresses`` is routed through ``apply_invite_addresses`` (parked
  51 |     for drafts, dispatched as invitations otherwise).
  52 | 
  53 |     Access-code redemption is skipped for DRAFT proposals (they may be
  54 |     abandoned, so the code must remain available); ``submit_draft`` consumes
  55 |     it once the draft becomes real. Likewise the create log is silently
  56 |     dropped by ``Submission.log_action`` while the state is DRAFT, and
  57 |     re-fired by ``submit_draft``.
  58 | 
  59 |     With ``send_initial_mails=True``, schedules the speaker acknowledgment
  60 |     (and optional organiser notification).
  61 | 
  62 |     Creates with a non-DRAFT, non-SUBMITTED initial state (the orga
  63 |     creating an already-accepted talk, say) fire ``before_submission_state_change``
  64 |     first so plugins can veto. Initial DRAFT/SUBMITTED transitions skip the
  65 |     signal, mirroring ``set_submission_state``.
  66 |     """
  67 |     is_speaker_state = submission.state in (
  68 |         SubmissionStates.SUBMITTED,
  69 |         SubmissionStates.DRAFT,
  70 |     )
  71 |     if not is_speaker_state:
  72 |         responses = before_submission_state_change.send_robust(
  73 |             submission.event,
  74 |             submission=submission,
  75 |             new_state=submission.state,
  76 |             user=user,
  77 |         )
  78 |         exceptions = [r[1] for r in responses if isinstance(r[1], SubmissionError)]
  79 |         if exceptions:
  80 |             raise exceptions[0]
  81 |     if submission._state.adding:
  82 |         submission.save()
  83 |     if submission.state != SubmissionStates.DRAFT:
  84 |         submission_state_change.send_robust(
  85 |             submission.event, submission=submission, old_state=None, user=user
  86 |         )
  87 |     update_talk_slots(submission)
  88 |     if tags:
  89 |         submission.tags.set(tags)
  90 |     # Initial speakers are folded into the ``.create`` log entry below;
  91 |     # passing no ``log_user`` to ``add_speaker`` skips its own
  92 |     # ``speakers.add`` log so the audit trail isn't duplicated.
  93 |     for speaker_user in speakers:
  94 |         add_speaker(submission, speaker_user.get_speaker(submission.event))
  95 |     submission.log_action(".create", person=user, orga=orga)
  96 |     if submission.image:
  97 |         submission.process_image("image")
  98 |     if submission.access_code and submission.state != SubmissionStates.DRAFT:
  99 |         redeem_access_code(submission.access_code)
 100 |     apply_invite_addresses(submission, invite_addresses, sender=user)
 101 |     if send_initial_mails:
 102 |         queue_initial_mails(submission, person=user)
 103 |     return submission
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 20, E = 28, V(G) = 10)

START → 1
1   L67–71: is_speaker_state = submission.state in ( … if not is_speaker_state:   đúng → 2   sai → 4
2   L72–79: responses = before_submission_state_change.s… … if exceptions:   đúng → 3   sai → 4
3   L80: raise exceptions[0]   → EXIT
4   L81: if submission._state.adding:   đúng → 5   sai → 6
5   L82: submission.save()   → 6
6   L83: if submission.state != SubmissionStates.DRAFT:   đúng → 7   sai → 8
7   L84: submission_state_change.send_robust(   → 8
8   L87–88: update_talk_slots(submission) … if tags:   sai → 10   đúng → 9
9   L89: submission.tags.set(tags)   → 10
10  L93: for speaker_user in speakers:   lặp → 11   thoát vòng lặp → 12
11  L94: add_speaker(submission, speaker_user.get_speaker(submission.event))   → 10
12  L95–96: submission.log_action(".create", person=user… … if submission.image:   đúng → 13   sai → 14
13  L97: submission.process_image("image")   → 14
14  L98: if submission.access_code and submission.state != SubmissionStates.DRAFT:   đúng → 15   sai → 16
15  L99: redeem_access_code(submission.access_code)   → 16
16  L100–101: apply_invite_addresses(submission, invite_ad… … if send_initial_mails:   đúng → 17   sai → 18
17  L102: queue_initial_mails(submission, person=user)   → 18
18  L103: return submission   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L71→L72 (Đúng)
  2. L71→L81 (Sai)
  3. L79→L80 (Đúng)
  4. L79→L81 (Sai)
  5. L81→L82 (Đúng)
  6. L81→L83 (Sai)
  7. L83→L84 (Đúng)
  8. L83→L87 (Sai)
  9. L88→L89 (Đúng)
  10. L88→L93 (Sai)
  11. L93→L94 (lặp)
  12. L93→L95 (thoát vòng lặp)
  13. L96→L97 (Đúng)
  14. L96→L98 (Sai)
  15. L98→L100 (Sai)
  16. L98→L99 (Đúng)
  17. L101→L102 (Đúng)
  18. L101→L103 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U066_create_submission.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.submission.domain.submission`
- Chữ ký gọi: `def create_submission(*, submission, user, orga=False, speakers=(), tags=(), invite_addresses=(), send_initial_mails=False)`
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
| `U066-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U066_create_submission.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
