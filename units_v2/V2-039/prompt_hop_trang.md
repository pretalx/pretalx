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
- Mã unit: `V2-039`
- Tên unit: `SpeakerMergeForm.__init__`
- Loại: `hàm khởi tạo (__init__)`
- Vị trí: `src/pretalx/person/interfaces/forms/profile.py`, dòng `250`–`316`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 250 |     def __init__(self, *args, merged, survivor, **kwargs):
 251 |         self.merged = merged
 252 |         self.survivor = survivor
 253 |         self.event = merged.event
 254 |         super().__init__(*args, **kwargs)
 255 |         self.items = []
 256 |         locale_names = dict(self.event.named_locales)
 257 |         for field in MERGE_PROFILE_FIELDS:
 258 |             merged_value = getattr(merged, field) or ""
 259 |             survivor_value = getattr(survivor, field) or ""
 260 |             if field == "locale":
 261 |                 merged_value = locale_names.get(merged_value, merged_value)
 262 |                 survivor_value = locale_names.get(survivor_value, survivor_value)
 263 |             self._add_item(
 264 |                 field,
 265 |                 label=cfp_field_label(
 266 |                     self.event,
 267 |                     field,
 268 |                     default=SpeakerProfile._meta.get_field(field).verbose_name,
 269 |                 ),
 270 |                 kind="markdown" if field == "biography" else "text",
 271 |                 merged_value=merged_value,
 272 |                 survivor_value=survivor_value,
 273 |             )
 274 |         if merged.profile_picture_id or survivor.profile_picture_id:
 275 |             self._add_item(
 276 |                 "picture",
 277 |                 label=_("Profile picture"),
 278 |                 kind="picture",
 279 |                 merged_value=merged.profile_picture,
 280 |                 survivor_value=survivor.profile_picture,
 281 |             )
 282 |         merged_availabilities = list(merged.availabilities.all())
 283 |         survivor_availabilities = list(survivor.availabilities.all())
 284 |         if merged_availabilities or survivor_availabilities:
 285 |             self._add_item(
 286 |                 "availability",
 287 |                 label=_("Availability"),
 288 |                 kind="availability",
 289 |                 merged_value=merged_availabilities,
 290 |                 survivor_value=survivor_availabilities,
 291 |             )
 292 |         questions = active_questions(self.event, target=QuestionTarget.SPEAKER)
 293 |         merged_answers = {
 294 |             answer.question_id: answer
 295 |             for answer in merged.answers.filter(question__in=questions).select_related(
 296 |                 "question"
 297 |             )
 298 |         }
 299 |         survivor_answers = {
 300 |             answer.question_id: answer
 301 |             for answer in survivor.answers.filter(
 302 |                 question__in=questions
 303 |             ).select_related("question")
 304 |         }
 305 |         for question in questions:
 306 |             merged_answer = merged_answers.get(question.pk)
 307 |             survivor_answer = survivor_answers.get(question.pk)
 308 |             if not merged_answer and not survivor_answer:
 309 |                 continue
 310 |             self._add_item(
 311 |                 f"question_{question.pk}",
 312 |                 label=question.question,
 313 |                 kind="text",
 314 |                 merged_value=merged_answer.answer_string if merged_answer else "",
 315 |                 survivor_value=survivor_answer.answer_string if survivor_answer else "",
 316 |             )
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 6 (Tổng nhánh C2: 12; N = 16, E = 21, V(G) = 7)

START → 1
1   L251–256: self.merged = merged … locale_names = dict(self.event.named_locales)   → 2
2   L257: for field in MERGE_PROFILE_FIELDS:   lặp → 3   thoát vòng lặp → 6
3   L258–260: merged_value = getattr(merged, field) or "" … if field == "locale":   đúng → 4   sai → 5
4   L261–262: merged_value = locale_names.get(merged_value… … survivor_value = locale_names.get(survivor_v…   → 5
5   L263: self._add_item(   → 2
6   L274: if merged.profile_picture_id or survivor.profile_picture_id:   đúng → 7   sai → 8
7   L275: self._add_item(   → 8
8   L282–284: merged_availabilities = list(merged.availabi… … if merged_availabilities or survivor_availab…   sai → 10   đúng → 9
9   L285: self._add_item(   → 10
10  L292–299: questions = active_questions(self.event, tar… … survivor_answers = {   → 11
11  L305: for question in questions:   lặp → 12   thoát vòng lặp → EXIT
12  L306–308: merged_answer = merged_answers.get(question.… … if not merged_answer and not survivor_answer:   đúng → 13   sai → 14
13  L309: continue   → 11
14  L310: self._add_item(   → 11

Danh sách nhánh C2 cần phủ:
  1. L257→L258 (lặp)
  2. L257→L274 (thoát vòng lặp)
  3. L260→L261 (Đúng)
  4. L260→L263 (Sai)
  5. L274→L275 (Đúng)
  6. L274→L282 (Sai)
  7. L284→L285 (Đúng)
  8. L284→L292 (Sai)
  9. L305→L306 (lặp)
  10. L305→thoát hàm (thoát vòng lặp)
  11. L308→L309 (Đúng)
  12. L308→L310 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.person.interfaces.forms.profile`
- Chữ ký gọi: `def __init__(self, *args, merged, survivor, **kwargs)`
- Phương thức của lớp `SpeakerMergeForm`
  - Hàm khởi tạo gốc: `def __init__(self, *args, merged, survivor, **kwargs)`
- Phụ thuộc cần chuẩn bị hoặc giả lập: Ngôn ngữ / chuỗi dịch (translation); Cơ sở dữ liệu Django ORM (@pytest.mark.django_db)
- Driver gọi trực tiếp: `from pretalx.person.interfaces.forms.profile import SpeakerMergeForm; SpeakerMergeForm.__init__(self_gia, ...)`
- Số lời gọi cần thay bằng stub: `4` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): active_questions, cfp_field_label, SpeakerProfile._meta.get_field | phương thức lớp cha qua super() (thay bằng stub): super().__init__ | phương thức/thuộc tính của self/cls (đối tượng giả): self._add_item | gọi trên tham số đầu vào (driver truyền đối tượng giả): merged.availabilities.all, survivor.availabilities.all, merged.answers.filter(question__in=questions).select_related, survivor.answers.filter(question__in=questions).select_rela…, merged.answers.filter, survivor.answers.filter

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
| `V2-039-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_039_SpeakerMergeForm___init.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
