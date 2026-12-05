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
- Mã unit: `U022`
- Tên unit: `resolve_log_changes`
- Loại: `hàm`
- Vị trí: `src/pretalx/common/log.py`, dòng `193`–`251`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 193 | def resolve_log_changes(activitylog):
 194 |     if not activitylog.data:
 195 |         return None
 196 |     raw_changes = activitylog.data.get("changes")
 197 |     if not raw_changes:
 198 |         return None
 199 |     obj = activitylog.content_object
 200 |     if not obj:
 201 |         return None
 202 |     result = {}
 203 |     for key, value in raw_changes.items():
 204 |         display = value.copy()
 205 |         if not value.get("old") and not value.get("new"):
 206 |             continue
 207 |         if key.startswith("question-"):
 208 |             question = None
 209 |             if activitylog.event:
 210 |                 question_pk = key.split("-", 1)[-1]
 211 |                 question = activitylog.event.questions.filter(pk=question_pk).first()
 212 |             if question:
 213 |                 display["question"] = question
 214 |                 display["label"] = question.question
 215 |         elif form_field := settings_form_fields().get(type(obj), {}).get(key):
 216 |             display["form_field"] = form_field
 217 |             display["label"] = form_field.label
 218 |             if key in ("locales", "content_locales"):
 219 |                 locale_names = dict(obj.available_content_locales)
 220 |                 display["choices"] = {
 221 |                     code: get_locale_name(code, locale_names) for code in locale_names
 222 |                 }
 223 |         elif "." in key:
 224 |             display["label"] = key.split(".")[-1].replace("_", " ").capitalize()
 225 |         else:
 226 |             try:
 227 |                 field = obj.__class__._meta.get_field(key)
 228 |                 display["field"] = field
 229 |                 if isinstance(field, (ManyToOneRel, ManyToManyRel)):
 230 |                     display["label"] = field.related_model._meta.verbose_name_plural
 231 |                 else:
 232 |                     display["label"] = field.verbose_name
 233 |                 match field:
 234 |                     case ForeignKey():
 235 |                         display["old_display"] = resolve_foreign_key(
 236 |                             field, value.get("old")
 237 |                         )
 238 |                         display["new_display"] = resolve_foreign_key(
 239 |                             field, value.get("new")
 240 |                         )
 241 |                     case ManyToManyField():
 242 |                         display["old_display"] = resolve_many_to_many(
 243 |                             field, value.get("old")
 244 |                         )
 245 |                         display["new_display"] = resolve_many_to_many(
 246 |                             field, value.get("new")
 247 |                         )
 248 |             except FieldDoesNotExist:
 249 |                 display["label"] = EXTRA_CHANGE_LABELS.get(key) or key.capitalize()
 250 |         result[key] = display
 251 |     return result
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 14 (Tổng nhánh C2: 28; N = 32, E = 45, V(G) = 15)

START → 1
1   L194: if not activitylog.data:   đúng → 2   sai → 3
2   L195: return None   → EXIT
3   L196–197: raw_changes = activitylog.data.get("changes") … if not raw_changes:   đúng → 4   sai → 5
4   L198: return None   → EXIT
5   L199–200: obj = activitylog.content_object … if not obj:   đúng → 6   sai → 7
6   L201: return None   → EXIT
7   L202: result = {}   → 8
8   L203: for key, value in raw_changes.items():   thoát vòng lặp → 30   lặp → 9
9   L204–205: display = value.copy() … if not value.get("old") and not value.get("n…   đúng → 10   sai → 11
10  L206: continue   → 8
11  L207: if key.startswith("question-"):   đúng → 12   sai → 16
12  L208–209: question = None … if activitylog.event:   đúng → 13   sai → 14
13  L210–211: question_pk = key.split("-", 1)[-1] … question = activitylog.event.questions.filte…   → 14
14  L212: if question:   đúng → 15   sai → 29
15  L213–214: display["question"] = question … display["label"] = question.question   → 29
16  L215: elif form_field := settings_form_fields().get(type(obj), {}).get(key):   đúng → 17   sai → 19
17  L216–218: display["form_field"] = form_field … if key in ("locales", "content_locales"):   đúng → 18   sai → 29
18  L219–220: locale_names = dict(obj.available_content_lo… … display["choices"] = {   → 29
19  L223: elif "." in key:   đúng → 20   sai → 21
20  L224: display["label"] = key.split(".")[-1].replace("_", " ").capitalize()   → 29
21  L226–229: try: … if isinstance(field, (ManyToOneRel, ManyToMa…   đúng → 22   sai → 23
22  L230: display["label"] = field.related_model._meta.verbose_name_plural   → 24
23  L232: display["label"] = field.verbose_name   → 24
24  L233–234: match field: … case ForeignKey():   khớp → 25   không khớp → 26
25  L235–238: display["old_display"] = resolve_foreign_key( … display["new_display"] = resolve_foreign_key(   → 29
26  L241: case ManyToManyField():   khớp → 27   không khớp → 29
27  L242–245: display["old_display"] = resolve_many_to_man… … display["new_display"] = resolve_many_to_man…   → 29
28  L248–249: except FieldDoesNotExist: … display["label"] = EXTRA_CHANGE_LABELS.get(k…   → 29
29  L250: result[key] = display   → 8
30  L251: return result   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L194→L195 (Đúng)
  2. L194→L196 (Sai)
  3. L197→L198 (Đúng)
  4. L197→L199 (Sai)
  5. L200→L201 (Đúng)
  6. L200→L202 (Sai)
  7. L203→L204 (lặp)
  8. L203→L251 (thoát vòng lặp)
  9. L205→L206 (Đúng)
  10. L205→L207 (Sai)
  11. L207→L208 (Đúng)
  12. L207→L215 (Sai)
  13. L209→L210 (Đúng)
  14. L209→L212 (Sai)
  15. L212→L213 (Đúng)
  16. L212→L250 (Sai)
  17. L215→L216 (Đúng)
  18. L215→L223 (Sai)
  19. L218→L219 (Đúng)
  20. L218→L250 (Sai)
  21. L223→L224 (Đúng)
  22. L223→L226 (Sai)
  23. L229→L230 (Đúng)
  24. L229→L232 (Sai)
  25. L234→L235 (khớp)
  26. L234→L241 (không khớp)
  27. L241→L242 (khớp)
  28. L241→L250 (không khớp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U022_resolve_log_changes.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.log`
- Chữ ký gọi: `def resolve_log_changes(activitylog)`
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
| `U022-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U022_resolve_log_changes.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
