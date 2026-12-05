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
- Mã unit: `V2-004`
- Tên unit: `merge_speaker_profiles`
- Loại: `hàm`
- Vị trí: `src/pretalx/person/domain/profile.py`, dòng `172`–`244`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 171 | @transaction.atomic
 172 | def merge_speaker_profiles(merged, survivor, *, choices, user=None):
 173 |     log_data = {"merged_code": merged.code, "choices": dict(choices)}
 174 | 
 175 |     for field in MERGE_PROFILE_FIELDS:
 176 |         if choices.get(field) == "merged":
 177 |             setattr(survivor, field, getattr(merged, field))
 178 | 
 179 |     if merged.internal_notes:
 180 |         log_data["internal_notes_merged"] = True
 181 |         if survivor.internal_notes:
 182 |             survivor.internal_notes = (
 183 |                 f"{survivor.internal_notes}\n\n{merged.internal_notes}"
 184 |             )
 185 |         else:
 186 |             survivor.internal_notes = merged.internal_notes
 187 |     if merged.has_arrived and not survivor.has_arrived:
 188 |         survivor.has_arrived = True
 189 |         log_data["has_arrived_merged"] = True
 190 | 
 191 |     discarded_picture = merged.profile_picture
 192 |     if choices.get("picture") == "merged" and merged.profile_picture:
 193 |         discarded_picture = survivor.profile_picture
 194 |         survivor.profile_picture = merged.profile_picture
 195 |         merged.profile_picture = None
 196 |         merged.save(update_fields=["profile_picture"])
 197 |         adopt_profile_picture(survivor, survivor.user)
 198 |     if discarded_picture:
 199 |         # Bump the timestamp so the regular file cleanup picks it up.
 200 |         discarded_picture.save(update_fields=["updated"])
 201 | 
 202 |     if choices.get("availability") == "merged":
 203 |         survivor.availabilities.all().delete()
 204 |         merged.availabilities.update(person=survivor)
 205 |     else:
 206 |         merged.availabilities.all().delete()
 207 | 
 208 |     survivor_answers = {
 209 |         answer.question_id: answer
 210 |         for answer in survivor.answers.select_related("question", "speaker__event")
 211 |     }
 212 |     for answer in merged.answers.select_related("question", "speaker__event"):
 213 |         choice = choices.get(f"question_{answer.question_id}")
 214 |         existing = survivor_answers.get(answer.question_id)
 215 |         if choice == "merged" or (choice is None and existing is None):
 216 |             if existing:
 217 |                 existing.delete()
 218 |             answer.speaker = survivor
 219 |             answer.save(update_fields=["speaker"])
 220 |         else:
 221 |             answer.delete()
 222 | 
 223 |     survivor_submissions = set(
 224 |         SpeakerRole.objects.filter(speaker=survivor).values_list(
 225 |             "submission_id", flat=True
 226 |         )
 227 |     )
 228 |     for role in SpeakerRole.objects.filter(speaker=merged):
 229 |         if role.submission_id in survivor_submissions:
 230 |             role.delete()
 231 |         else:
 232 |             role.speaker = survivor
 233 |             role.save(update_fields=["speaker"])
 234 | 
 235 |     merged.feedback.update(speaker=survivor)
 236 | 
 237 |     for mail in merged.mails.all():
 238 |         mail.to_speakers.add(survivor)
 239 |         mail.to_speakers.remove(merged)
 240 | 
 241 |     merged.delete()
 242 |     survivor.save()
 243 |     survivor.log_action("pretalx.speaker.merge", person=user, data=log_data)
 244 |     return survivor
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 14 (Tổng nhánh C2: 28; N = 35, E = 48, V(G) = 15)

START → 1
1   L173: log_data = {"merged_code": merged.code, "choices": dict(choices)}   → 2
2   L175: for field in MERGE_PROFILE_FIELDS:   lặp → 3   thoát vòng lặp → 5
3   L176: if choices.get(field) == "merged":   sai → 2   đúng → 4
4   L177: setattr(survivor, field, getattr(merged, field))   → 2
5   L179: if merged.internal_notes:   đúng → 6   sai → 9
6   L180–181: log_data["internal_notes_merged"] = True … if survivor.internal_notes:   đúng → 7   sai → 8
7   L182: survivor.internal_notes = (   → 9
8   L186: survivor.internal_notes = merged.internal_notes   → 9
9   L187: if merged.has_arrived and not survivor.has_arrived:   đúng → 10   sai → 11
10  L188–189: survivor.has_arrived = True … log_data["has_arrived_merged"] = True   → 11
11  L191–192: discarded_picture = merged.profile_picture … if choices.get("picture") == "merged" and me…   đúng → 12   sai → 13
12  L193–197: discarded_picture = survivor.profile_picture … adopt_profile_picture(survivor, survivor.use…   → 13
13  L198: if discarded_picture:   đúng → 14   sai → 15
14  L200: discarded_picture.save(update_fields=["updated"])   → 15
15  L202: if choices.get("availability") == "merged":   đúng → 16   sai → 17
16  L203–204: survivor.availabilities.all().delete() … merged.availabilities.update(person=survivor)   → 18
17  L206: merged.availabilities.all().delete()   → 18
18  L208: survivor_answers = {   → 19
19  L212: for answer in merged.answers.select_related("question", "speaker__event"):   lặp → 20   thoát vòng lặp → 25
20  L213–215: choice = choices.get(f"question_{answer.ques… … if choice == "merged" or (choice is None and…   đúng → 21   sai → 24
21  L216: if existing:   đúng → 22   sai → 23
22  L217: existing.delete()   → 23
23  L218–219: answer.speaker = survivor … answer.save(update_fields=["speaker"])   → 19
24  L221: answer.delete()   → 19
25  L223: survivor_submissions = set(   → 26
26  L228: for role in SpeakerRole.objects.filter(speaker=merged):   lặp → 27   thoát vòng lặp → 30
27  L229: if role.submission_id in survivor_submissions:   đúng → 28   sai → 29
28  L230: role.delete()   → 26
29  L232–233: role.speaker = survivor … role.save(update_fields=["speaker"])   → 26
30  L235: merged.feedback.update(speaker=survivor)   → 31
31  L237: for mail in merged.mails.all():   lặp → 32   thoát vòng lặp → 33
32  L238–239: mail.to_speakers.add(survivor) … mail.to_speakers.remove(merged)   → 31
33  L241–244: merged.delete() … return survivor   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L175→L176 (lặp)
  2. L175→L179 (thoát vòng lặp)
  3. L176→L175 (Sai)
  4. L176→L177 (Đúng)
  5. L179→L180 (Đúng)
  6. L179→L187 (Sai)
  7. L181→L182 (Đúng)
  8. L181→L186 (Sai)
  9. L187→L188 (Đúng)
  10. L187→L191 (Sai)
  11. L192→L193 (Đúng)
  12. L192→L198 (Sai)
  13. L198→L200 (Đúng)
  14. L198→L202 (Sai)
  15. L202→L203 (Đúng)
  16. L202→L206 (Sai)
  17. L212→L213 (lặp)
  18. L212→L223 (thoát vòng lặp)
  19. L215→L216 (Đúng)
  20. L215→L221 (Sai)
  21. L216→L217 (Đúng)
  22. L216→L218 (Sai)
  23. L228→L229 (lặp)
  24. L228→L235 (thoát vòng lặp)
  25. L229→L230 (Đúng)
  26. L229→L232 (Sai)
  27. L237→L238 (lặp)
  28. L237→L241 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_004_merge_speaker_profiles.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.person.domain.profile`
- Chữ ký gọi: `def merge_speaker_profiles(merged, survivor, *, choices, user=None)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.person.domain.profile import merge_speaker_profiles; merge_speaker_profiles(...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Có`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp/biến cùng module (thay bằng stub): adopt_profile_picture | truy cập CSDL qua ORM/transaction (thay bằng stub): SpeakerRole.objects.filter, SpeakerRole.objects.filter(speaker=survivor).values_list, @transaction.atomic | gọi trên tham số đầu vào (driver truyền đối tượng giả): merged.answers.select_related, merged.feedback.update, merged.mails.all, merged.delete, survivor.save, survivor.log_action, … (+8)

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
| `V2-004-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_004_merge_speaker_profiles.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
