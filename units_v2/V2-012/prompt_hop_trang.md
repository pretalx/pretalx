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
- Mã unit: `V2-012`
- Tên unit: `talk_card`
- Loại: `hàm`
- Vị trí: `src/pretalx/agenda/views/ascii.py`, dòng `41`–`108`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
  41 | def talk_card(talk, col_width):
  42 |     empty_line = " " * col_width
  43 |     text_width = col_width - 4
  44 |     titlelines = textwrap.wrap(
  45 |         strip_control_characters(
  46 |             talk.submission.title if talk.submission else str(talk.description)
  47 |         ),
  48 |         text_width,
  49 |     )
  50 |     height = talk.duration // 5 - 1
  51 |     yielded_lines = 0
  52 | 
  53 |     max_title_lines = 1 if height <= 5 else height - 4
  54 |     if len(titlelines) > max_title_lines:
  55 |         titlelines, remainder = (
  56 |             titlelines[:max_title_lines],
  57 |             titlelines[max_title_lines:],
  58 |         )
  59 |         last_line = titlelines[-1] + " " + " ".join(remainder)
  60 |         titlelines[-1] = last_line[: text_width - 1] + "…"
  61 | 
  62 |     height_after_title = height - len(titlelines)
  63 |     join_speaker_and_locale = height_after_title <= 3 and talk.submission
  64 |     speaker_str = (
  65 |         strip_control_characters(talk.submission.display_speaker_names)
  66 |         if talk.submission
  67 |         else ""
  68 |     )
  69 |     cutoff = (text_width - 4) if join_speaker_and_locale else text_width
  70 |     speaker_str = (
  71 |         speaker_str[: cutoff - 1] + "…" if len(speaker_str) > cutoff else speaker_str
  72 |     )
  73 | 
  74 |     if height > 4:
  75 |         yield empty_line
  76 |         yielded_lines += 1
  77 |     for line in titlelines:
  78 |         yield f"  \033[1m{line:<{text_width}}\033[0m  "
  79 |         yielded_lines += 1
  80 |     if height_after_title > 2:
  81 |         yield empty_line
  82 |         yielded_lines += 1
  83 |     if speaker_str:
  84 |         if join_speaker_and_locale:
  85 |             yield (
  86 |                 f"  \033[33m{speaker_str:<{text_width - 4}}\033[0m"
  87 |                 f"  \033[38;5;246m{talk.submission.content_locale:<2}\033[0m  "
  88 |             )
  89 |             yielded_lines += 1
  90 |         else:
  91 |             yield f"  \033[33m{speaker_str:<{text_width}}\033[0m  "
  92 |             yielded_lines += 1
  93 |             if height_after_title > 4:
  94 |                 yield empty_line
  95 |                 yielded_lines += 1
  96 |             yield (
  97 |                 " " * (text_width - 2)
  98 |                 + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
  99 |             )
 100 |             yielded_lines += 1
 101 |     elif talk.submission:
 102 |         yield (
 103 |             " " * (text_width - 2)
 104 |             + f"  \033[38;5;246m{talk.submission.content_locale}\033[0m  "
 105 |         )
 106 |         yielded_lines += 1
 107 |     for __ in repeat(None, height - yielded_lines + 1):
 108 |         yield empty_line
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 9 (Tổng nhánh C2: 18; N = 20, E = 28, V(G) = 10)

START → 1
1   L42–54: empty_line = " " * col_width … if len(titlelines) > max_title_lines:   đúng → 2   sai → 3
2   L55–60: titlelines, remainder = ( … titlelines[-1] = last_line[: text_width - 1]…   → 3
3   L62–74: height_after_title = height - len(titlelines) … if height > 4:   đúng → 4   sai → 5
4   L75–76: yield empty_line … yielded_lines += 1   → 5
5   L77: for line in titlelines:   lặp → 6   thoát vòng lặp → 7
6   L78–79: yield f" \033[1m{line:<{text_width}}\033[0m " … yielded_lines += 1   → 5
7   L80: if height_after_title > 2:   đúng → 8   sai → 9
8   L81–82: yield empty_line … yielded_lines += 1   → 9
9   L83: if speaker_str:   đúng → 10   sai → 15
10  L84: if join_speaker_and_locale:   đúng → 11   sai → 12
11  L85–89: yield ( … yielded_lines += 1   → 17
12  L91–93: yield f" \033[33m{speaker_str:<{text_width}}… … if height_after_title > 4:   đúng → 13   sai → 14
13  L94–95: yield empty_line … yielded_lines += 1   → 14
14  L96–100: yield ( … yielded_lines += 1   → 17
15  L101: elif talk.submission:   đúng → 16   sai → 17
16  L102–106: yield ( … yielded_lines += 1   → 17
17  L107: for __ in repeat(None, height - yielded_lines + 1):   lặp → 18   thoát vòng lặp → EXIT
18  L108: yield empty_line   → 17

Danh sách nhánh C2 cần phủ:
  1. L54→L55 (Đúng)
  2. L54→L62 (Sai)
  3. L74→L75 (Đúng)
  4. L74→L77 (Sai)
  5. L77→L78 (lặp)
  6. L77→L80 (thoát vòng lặp)
  7. L80→L81 (Đúng)
  8. L80→L83 (Sai)
  9. L83→L101 (Sai)
  10. L83→L84 (Đúng)
  11. L84→L85 (Đúng)
  12. L84→L91 (Sai)
  13. L93→L94 (Đúng)
  14. L93→L96 (Sai)
  15. L101→L102 (Đúng)
  16. L101→L107 (Sai)
  17. L107→L108 (lặp)
  18. L107→thoát hàm (thoát vòng lặp)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit_v2/bo_test_c2/test_V2_012_talk_card.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.agenda.views.ascii`
- Chữ ký gọi: `def talk_card(talk, col_width)`
- Có thể truyền dữ liệu Python trực tiếp hoặc đối tượng nhẹ (`SimpleNamespace`, `MagicMock`) mà không cần DB.
- Driver gọi trực tiếp: `from pretalx.agenda.views.ascii import talk_card; talk_card(...)`
- Số lời gọi cần thay bằng stub: `1` (Cần stub DB: `Không`)
- Danh sách phụ thuộc cần stub/đối tượng giả: hàm/lớp khác của pretalx (thay bằng stub): strip_control_characters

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
| `V2-012-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit_v2/bo_test_c2/test_V2_012_talk_card.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
