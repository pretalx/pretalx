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
- Mã unit: `U058`
- Tên unit: `apply_uploaded_options`
- Loại: `hàm`
- Vị trí: `src/pretalx/submission/domain/question.py`, dòng `42`–`90`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  42 | def apply_uploaded_options(*, question, options, replace):
  43 |     from i18nfield.strings import LazyI18nString, override  # noqa: PLC0415 -- slow import
  44 | 
  45 |     if not options:
  46 |         return
  47 | 
  48 |     if replace:
  49 |         with transaction.atomic():
  50 |             question.answers.all().delete()
  51 |             question.options.all().delete()
  52 |             for index, option in enumerate(options):
  53 |                 question.options.create(answer=option, position=index + 1)
  54 |         return
  55 | 
  56 |     existing_options = question.options.all()
  57 |     use_i18n = isinstance(options[0], LazyI18nString) and question.event.is_multilingual
  58 |     if use_i18n:
  59 |         existing_by_key = {str(opt.answer): opt for opt in existing_options}
  60 |     else:
  61 |         # Monolingual i18n strings with strings aren't equal, so we normalise.
  62 |         with override(question.event.locale):
  63 |             existing_by_key = {str(opt.answer): opt for opt in existing_options}
  64 |             options = [str(opt) for opt in options]
  65 | 
  66 |     new_option_data = []
  67 |     changed_options = []
  68 |     for index, option in enumerate(options):
  69 |         key = str(option)
  70 |         if key not in existing_by_key:
  71 |             new_option_data.append((option, index + 1))
  72 |         else:
  73 |             existing_option = existing_by_key[key]
  74 |             if existing_option.position != index + 1:
  75 |                 existing_option.position = index + 1
  76 |                 changed_options.append(existing_option)
  77 | 
  78 |     new_options = []
  79 |     if new_option_data:
  80 |         codes = AnswerOption.generate_unique_codes(
  81 |             len(new_option_data), question=question
  82 |         )
  83 |         for (option, position), code in zip(new_option_data, codes, strict=False):
  84 |             new_options.append(
  85 |                 AnswerOption(
  86 |                     question=question, answer=option, position=position, identifier=code
  87 |                 )
  88 |             )
  89 |     AnswerOption.objects.bulk_create(new_options)
  90 |     AnswerOption.objects.bulk_update(changed_options, ["position"])
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 24, E = 31, V(G) = 10)

START → 1
1   L43: from i18nfield.strings import LazyI18nString, override # noqa: PLC0415 -- slow import
2   L45: if not options:   đúng → 3   sai → 4
3   L46: return   → EXIT
4   L48: if replace:   đúng → 5   sai → 9
5   L49–51: with transaction.atomic(): … question.options.all().delete()   → 6
6   L52: for index, option in enumerate(options):   lặp → 7   thoát vòng lặp → 8
7   L53: question.options.create(answer=option, position=index + 1)   → 6
8   L54: return   → EXIT
9   L56–58: existing_options = question.options.all() … if use_i18n:   đúng → 10   sai → 11
10  L59: existing_by_key = {str(opt.answer): opt for opt in existing_options}   → 12
11  L62–64: with override(question.event.locale): … options = [str(opt) for opt in options]   → 12
12  L66–67: new_option_data = [] … changed_options = []   → 13
13  L68: for index, option in enumerate(options):   lặp → 14   thoát vòng lặp → 18
14  L69–70: key = str(option) … if key not in existing_by_key:   đúng → 15   sai → 16
15  L71: new_option_data.append((option, index + 1))   → 13
16  L73–74: existing_option = existing_by_key[key] … if existing_option.position != index + 1:   sai → 13   đúng → 17
17  L75–76: existing_option.position = index + 1 … changed_options.append(existing_option)   → 13
18  L78–79: new_options = [] … if new_option_data:   đúng → 19   sai → 22
19  L80: codes = AnswerOption.generate_unique_codes(   → 20
20  L83: for (option, position), code in zip(new_option_data, codes, strict=False):   lặp → 21   thoát vòng lặp → 22
21  L84: new_options.append(   → 20
22  L89–90: AnswerOption.objects.bulk_create(new_options) … AnswerOption.objects.bulk_update(changed_opt…   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L45→L46 (Đúng)
  2. L45→L48 (Sai)
  3. L48→L49 (Đúng)
  4. L48→L56 (Sai)
  5. L52→L53 (lặp)
  6. L52→L54 (thoát vòng lặp)
  7. L58→L59 (Đúng)
  8. L58→L62 (Sai)
  9. L68→L69 (lặp)
  10. L68→L78 (thoát vòng lặp)
  11. L70→L71 (Đúng)
  12. L70→L73 (Sai)
  13. L74→L68 (Sai)
  14. L74→L75 (Đúng)
  15. L79→L80 (Đúng)
  16. L79→L89 (Sai)
  17. L83→L84 (lặp)
  18. L83→L89 (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U058_apply_uploaded_options.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.submission.domain.question`
- Chữ ký gọi: `def apply_uploaded_options(*, question, options, replace)`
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
| `U058-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U058_apply_uploaded_options.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
