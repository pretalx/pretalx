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
- Mã unit: `U012`
- Tên unit: `bulk_create_drafts`
- Loại: `hàm`
- Vị trí: `src/pretalx/mail/domain/queue.py`, dòng `62`–`151`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  62 | def bulk_create_drafts(template, recipients, *, progress=None):
  63 |     """Bulk-render the template over recipient data, collapsing
  64 |     identical (speaker, subject, text) tuples and saving unique
  65 |     emails as draft.
  66 | 
  67 |     Returns (saved_mails, render_failures).
  68 |     """
  69 |     event = template.event
  70 | 
  71 |     speaker_ids = {r["speaker_id"] for r in recipients if "speaker_id" in r}
  72 |     speakers_by_id = {
  73 |         s.pk: s
  74 |         for s in SpeakerProfile.objects.filter(
  75 |             pk__in=speaker_ids, event=event
  76 |         ).select_related("user", "event")
  77 |     }
  78 |     user_ids = {r["user_id"] for r in recipients if "speaker_id" not in r}
  79 |     speakers_by_user_id = {
  80 |         s.user_id: s
  81 |         for s in SpeakerProfile.objects.filter(
  82 |             user_id__in=user_ids, event=event
  83 |         ).select_related("user", "event")
  84 |     }
  85 | 
  86 |     sub_ids = {r["submission_id"] for r in recipients if "submission_id" in r}
  87 |     subs_by_id = {
  88 |         s.pk: s
  89 |         for s in Submission.objects.filter(pk__in=sub_ids, event=event).select_related(
  90 |             "track", "submission_type", "event"
  91 |         )
  92 |     }
  93 | 
  94 |     slot_ids = {r["slot_id"] for r in recipients if "slot_id" in r}
  95 |     slots_by_id = {
  96 |         s.pk: s
  97 |         for s in TalkSlot.objects.filter(
  98 |             pk__in=slot_ids, schedule__event=event
  99 |         ).select_related(
 100 |             "submission",
 101 |             "submission__event",
 102 |             "submission__track",
 103 |             "submission__submission_type",
 104 |             "schedule",
 105 |             "room",
 106 |         )
 107 |     }
 108 | 
 109 |     total = len(recipients)
 110 |     render_failures = 0
 111 |     dedup_groups = {}
 112 | 
 113 |     for i, entry in enumerate(recipients):
 114 |         if progress:
 115 |             progress(i + 1, total)
 116 |         if speaker_id := entry.get("speaker_id"):
 117 |             speaker = speakers_by_id.get(speaker_id)
 118 |         else:
 119 |             speaker = speakers_by_user_id.get(entry["user_id"])
 120 |         if speaker is None:
 121 |             continue
 122 | 
 123 |         context = {"user": Recipient(speaker)}
 124 |         if submission_id := entry.get("submission_id"):
 125 |             context["submission"] = subs_by_id.get(submission_id)
 126 |         if slot_id := entry.get("slot_id"):
 127 |             context["slot"] = slots_by_id.get(slot_id)
 128 | 
 129 |         locale = speaker.effective_locale
 130 |         if submission := context.get("submission"):
 131 |             locale = submission.get_email_locale(locale)
 132 | 
 133 |         try:
 134 |             mail = render_template_to_mail(
 135 |                 template, locale=locale, context_kwargs=context
 136 |             )
 137 |         except SendMailException:
 138 |             render_failures += 1
 139 |             continue
 140 | 
 141 |         key = (speaker, mail.subject, mail.text)
 142 |         _, submissions = dedup_groups.setdefault(key, (mail, []))
 143 |         if submission := context.get("submission"):
 144 |             submissions.append(submission)
 145 | 
 146 |     saved_mails = []
 147 |     with transaction.atomic():
 148 |         for (speaker, _, _), (mail, submissions) in dedup_groups.items():
 149 |             if save_draft(mail, to_speakers=[speaker], submissions=submissions):
 150 |                 saved_mails.append(mail)
 151 |     return saved_mails, render_failures
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 10 (Tổng nhánh C2: 20; N = 25, E = 34, V(G) = 11)

START → 1
1   L69–111: event = template.event … dedup_groups = {}   → 2
2   L113: for i, entry in enumerate(recipients):   thoát vòng lặp → 19   lặp → 3
3   L114: if progress:   đúng → 4   sai → 5
4   L115: progress(i + 1, total)   → 5
5   L116: if speaker_id := entry.get("speaker_id"):   đúng → 6   sai → 7
6   L117: speaker = speakers_by_id.get(speaker_id)   → 8
7   L119: speaker = speakers_by_user_id.get(entry["user_id"])   → 8
8   L120: if speaker is None:   sai → 10   đúng → 9
9   L121: continue   → 2
10  L123–124: context = {"user": Recipient(speaker)} … if submission_id := entry.get("submission_id…   đúng → 11   sai → 12
11  L125: context["submission"] = subs_by_id.get(submission_id)   → 12
12  L126: if slot_id := entry.get("slot_id"):   đúng → 13   sai → 14
13  L127: context["slot"] = slots_by_id.get(slot_id)   → 14
14  L129–130: locale = speaker.effective_locale … if submission := context.get("submission"):   đúng → 15   sai → 16
15  L131: locale = submission.get_email_locale(locale)   → 16
16  L133–143: try: … if submission := context.get("submission"):   đúng → 18   sai → 2
17  L137–139: except SendMailException: … continue   → 2
18  L144: submissions.append(submission)   → 2
19  L146–147: saved_mails = [] … with transaction.atomic():   → 20
20  L148: for (speaker, _, _), (mail, submissions) in dedup_groups.items():   lặp → 21   thoát vòng lặp → 23
21  L149: if save_draft(mail, to_speakers=[speaker], submissions=submissions):   sai → 20   đúng → 22
22  L150: saved_mails.append(mail)   → 20
23  L151: return saved_mails, render_failures   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L113→L114 (lặp)
  2. L113→L146 (thoát vòng lặp)
  3. L114→L115 (Đúng)
  4. L114→L116 (Sai)
  5. L116→L117 (Đúng)
  6. L116→L119 (Sai)
  7. L120→L121 (Đúng)
  8. L120→L123 (Sai)
  9. L124→L125 (Đúng)
  10. L124→L126 (Sai)
  11. L126→L127 (Đúng)
  12. L126→L129 (Sai)
  13. L130→L131 (Đúng)
  14. L130→L133 (Sai)
  15. L143→L113 (Sai)
  16. L143→L144 (Đúng)
  17. L148→L149 (lặp)
  18. L148→L151 (thoát vòng lặp)
  19. L149→L148 (Sai)
  20. L149→L150 (Đúng)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U012_bulk_create_drafts.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.mail.domain.queue`
- Chữ ký gọi: `def bulk_create_drafts(template, recipients, *, progress=None)`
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
| `U012-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U012_bulk_create_drafts.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
