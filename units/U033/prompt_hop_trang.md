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
- Mã unit: `U033`
- Tên unit: `PretalxTable._apply_ordering`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/table.py`, dòng `435`–`501`

Mã nguồn (số ở đầu dòng là số dòng thật trong tệp nguồn):
```python
 435 |     def _apply_ordering(self, queryset, ordering):
 436 |         """Apply multi-column ordering to the queryset, handling function-based columns.
 437 | 
 438 |         django_tables2's default ordering mechanism (TableQuerysetData.order_by) has a
 439 |         limitation: when a column's order() method returns modified=True, it stops
 440 |         processing subsequent columns. This means multi-column sorting doesn't work
 441 |         when function-based columns are involved.
 442 | 
 443 |         This method applies all ordering ourselves by:
 444 |         1. Iterating through all columns in the ordering
 445 |         2. For function-based columns (FunctionOrderMixin), applying their annotation
 446 |         3. For columns with apply_custom_ordering (like QuestionColumn), using that
 447 |         4. For traditional columns, using their accessor
 448 |         5. Applying all orderings at once with a single order_by() call
 449 | 
 450 |         This ensures multi-column sorting works correctly even when mixing function-based
 451 |         and traditional columns.
 452 |         """
 453 |         if not ordering:
 454 |             return queryset
 455 | 
 456 |         order_by_fields = []
 457 |         for field in ordering:
 458 |             descending = field.startswith("-")
 459 |             column_name = field[1:] if descending else field
 460 |             if column_name not in self.columns:
 461 |                 continue
 462 | 
 463 |             bound_column = self.columns[column_name]
 464 |             column = bound_column.column
 465 | 
 466 |             # Check if this is a FunctionOrderMixin column
 467 |             if (
 468 |                 hasattr(column, "apply_function_ordering")
 469 |                 and column.order_function_lookup
 470 |             ):
 471 |                 queryset, order_keys = column.apply_function_ordering(
 472 |                     queryset, descending
 473 |                 )
 474 |                 order_by_fields.extend(order_keys)
 475 |             # Check if this column has apply_custom_ordering (e.g., QuestionColumn)
 476 |             elif hasattr(column, "apply_custom_ordering"):
 477 |                 queryset, order_keys = column.apply_custom_ordering(
 478 |                     queryset, descending
 479 |                 )
 480 |                 order_by_fields.extend(order_keys)
 481 |             elif bound_column.order_by:
 482 |                 for accessor in bound_column.order_by:
 483 |                     accessor_str = str(accessor)
 484 |                     if descending and not accessor_str.startswith("-"):
 485 |                         order_by_fields.append(f"-{accessor_str}")
 486 |                     elif not descending and accessor_str.startswith("-"):
 487 |                         order_by_fields.append(accessor_str[1:])
 488 |                     else:
 489 |                         order_by_fields.append(accessor_str)
 490 |             elif self._is_model_field(column_name):
 491 |                 order_key = f"-{column_name}" if descending else column_name
 492 |                 order_by_fields.append(order_key)
 493 |             # Skip columns that can't be ordered (e.g., deleted question columns)
 494 | 
 495 |         if order_by_fields:
 496 |             # Add pk tiebreaker field here so it only goes to the db, not to
 497 |             # the template-defining _order_by
 498 |             order_by_fields.append("pk")
 499 |             queryset = queryset.order_by(*order_by_fields)
 500 | 
 501 |         return queryset
```

## 3.2. CFG của unit

CFG đã được dựng sẵn bằng công cụ phân tích mã nguồn (`tools/whitebox/wb_cfg.py`):
```text
Số điểm rẽ nhánh: 11 (Tổng nhánh C2: 22; N = 24, E = 34, V(G) = 12)

START → 1
1   L453: if not ordering:   đúng → 2   sai → 3
2   L454: return queryset   → EXIT
3   L456: order_by_fields = []   → 4
4   L457: for field in ordering:   thoát vòng lặp → 20   lặp → 5
5   L458–460: descending = field.startswith("-") … if column_name not in self.columns:   đúng → 6   sai → 7
6   L461: continue   → 4
7   L463–467: bound_column = self.columns[column_name] … if (   đúng → 8   sai → 9
8   L471–474: queryset, order_keys = column.apply_function… … order_by_fields.extend(order_keys)   → 4
9   L476: elif hasattr(column, "apply_custom_ordering"):   đúng → 10   sai → 11
10  L477–480: queryset, order_keys = column.apply_custom_o… … order_by_fields.extend(order_keys)   → 4
11  L481: elif bound_column.order_by:   đúng → 12   sai → 18
12  L482: for accessor in bound_column.order_by:   lặp → 13   thoát vòng lặp → 4
13  L483–484: accessor_str = str(accessor) … if descending and not accessor_str.startswit…   đúng → 14   sai → 15
14  L485: order_by_fields.append(f"-{accessor_str}")   → 12
15  L486: elif not descending and accessor_str.startswith("-"):   đúng → 16   sai → 17
16  L487: order_by_fields.append(accessor_str[1:])   → 12
17  L489: order_by_fields.append(accessor_str)   → 12
18  L490: elif self._is_model_field(column_name):   đúng → 19   sai → 4
19  L491–492: order_key = f"-{column_name}" if descending … … order_by_fields.append(order_key)   → 4
20  L495: if order_by_fields:   đúng → 21   sai → 22
21  L498–499: order_by_fields.append("pk") … queryset = queryset.order_by(*order_by_field…   → 22
22  L501: return queryset   → EXIT

Danh sách nhánh C2 cần phủ:
  1. L453→L454 (Đúng)
  2. L453→L456 (Sai)
  3. L457→L458 (lặp)
  4. L457→L495 (thoát vòng lặp)
  5. L460→L461 (Đúng)
  6. L460→L463 (Sai)
  7. L467→L471 (Đúng)
  8. L467→L476 (Sai)
  9. L476→L477 (Đúng)
  10. L476→L481 (Sai)
  11. L481→L482 (Đúng)
  12. L481→L490 (Sai)
  13. L482→L457 (thoát vòng lặp)
  14. L482→L483 (lặp)
  15. L484→L485 (Đúng)
  16. L484→L486 (Sai)
  17. L486→L487 (Đúng)
  18. L486→L489 (Sai)
  19. L490→L457 (Sai)
  20. L490→L491 (Đúng)
  21. L495→L498 (Đúng)
  22. L495→L501 (Sai)
```

**Cách đọc:** dòng đầu cho biết số điểm rẽ nhánh, số khối cơ bản `N`, số cạnh `E` và `V(G)`. Mỗi dòng tiếp theo là **một node** (`START`, `1, 2, ...`, `EXIT`): số node, dòng mã tương ứng, và mũi tên tới node tiếp theo (`đúng → x  sai → y`, `lặp → x  thoát → y`, hoặc `→ x`).
- Nếu thấy CFG không khớp với mã nguồn, **tin mã nguồn** và ghi chú lại.
- Khi trả lời, gọi đúng số node hoặc cặp dòng `L<nguồn>→L<đích>` ghi trong CFG.



## 3.3. Cách gọi unit và chuẩn bị dữ liệu trong file test
- File test đích: `kiemthu_tests/Unit/bo_test_c2/test_U033_PretalxTable__apply_ordering.py`
- Môi trường `kiemthu_tests/conftest.py` tự động tắt kiểm tra phạm vi sự kiện (`scopes_disabled`), xóa bộ nhớ đệm (`cache`) sau mỗi test và tạo file JS giả cho widget.

- Đường dẫn import: `pretalx.common.tables.table`
- Chữ ký gọi: `def _apply_ordering(self, queryset, ordering)`
- Phương thức của lớp `PretalxTable`
  - Hàm khởi tạo gốc: `def __init__(self, *args, event=None, user=None, has_update_permission=None, has_delete_permission=None, filterset=None, for_export=False, **kwargs)`
- Có thể truyền dữ liệu Python trực tiếp hoặc đối tượng nhẹ (`SimpleNamespace`, `MagicMock`) mà không cần DB.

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
| `U033-WB-01` | `P1` | `...` | `...` | `L...→L... (Đúng); ...` | *(Pass / Fail)* |

**C. Nhánh không test** (nếu có): nhánh nào, vì sao. Kèm 1 dòng: `C2 dự kiến = <số nhánh có test> / <tổng số nhánh>` (hoặc số điều kiện con đã phủ nếu `C2 = N/A`).

**D. File test**: đúng **một** khối mã Python đầy đủ (không viết `...` thay cho phần code thiếu), dòng đầu ghi `# FILE: kiemthu_tests/Unit/bo_test_c2/test_U033_PretalxTable__apply_ordering.py`. Ngay trên mỗi hàm test (hoặc khối `@pytest.mark.parametrize`) có 1 dòng chú thích ghi path/nhánh tương ứng.

---

# 7. LƯU Ý

- Chỉ dùng đúng tên hàm, tên thuộc tính, kiểu dữ liệu có thật trong `src/pretalx/` và các công cụ ở mục 3.3. Không tự bịa hàm.
- Không sửa mã nguồn của `pretalx`.
- Không giải thích lý thuyết ngoài các bảng và mã nguồn ở mục 6.
