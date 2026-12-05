# 1. NHIỆM VỤ

Bạn là kỹ sư kiểm thử phần mềm. Hãy đọc mã nguồn của **một hàm hoặc phương thức Python** (gọi là **unit**) ở mục 3 và viết **bảng đặc tả hành vi** cho unit đó.

- Dự án: **pretalx** (hệ thống quản lý hội nghị viết bằng Python và Django).
- Dự án không có sẵn tài liệu mô tả chi tiết cho từng hàm. Bạn cần đọc mã nguồn để rút ra **unit làm gì** (với đầu vào nào thì cho ra kết quả nào), **không** kể lại từng câu lệnh bên trong.

---

# 2. KHÁI NIỆM VÀ QUY ƯỚC

- **Unit (đơn vị kiểm thử)**: một hàm riêng lẻ, một phương thức của lớp (`class`), một thuộc tính tự tính (`@property` / `@cached_property`), hoặc hàm khởi tạo đối tượng (`__init__`).
- **Input**: chỉ gồm các dữ liệu **truyền từ bên ngoài vào** unit để quyết định kết quả (tuyệt đối **không** đưa biến cục bộ khai báo hoặc tính toán bên trong thân hàm vào bảng Input). Các nguồn Input hợp lệ gồm:
  - `tham số`: giá trị truyền trực tiếp trong dấu ngoặc của hàm/phương thức.
  - `self`: thuộc tính trạng thái đầu vào đã có sẵn trên đối tượng trước khi gọi.
  - `DB` / `cấu hình` / `request` / `môi trường`: dữ liệu hệ thống gắn trực tiếp với đối tượng/yêu cầu truyền vào (ví dụ sự kiện, thời gian hiện tại, ngôn ngữ).
- **Kiểu dữ liệu & định dạng chuẩn trong bảng Input**: luôn ghi rõ kiểu cụ thể (`int`, `float` / `Decimal` 2 chữ số sau dấu phẩy, `str`, `bool`, `list`/`set`/`dict`, `date` dạng `YYYY-MM-DD`, `datetime` dạng `YYYY-MM-DD HH:MM:SS`, `Enum`, `Model` hoặc `None`).
- **Miền giá trị**: các nhóm giá trị mà unit xử lý khác nhau (ví dụ: không có giá trị `None`, chuỗi rỗng, nhỏ hơn 0, bằng 0, lớn hơn 0; hoặc trước hạn chót, đúng hạn chót, quá hạn chót). Đây là cơ sở để chia nhóm kiểm thử hộp đen ở bước sau.
- **Output**: mọi kết quả có thể xảy ra ứng với từng điều kiện của Input, gồm:
  - Giá trị hàm trả về.
  - Lỗi (ngoại lệ) được ném ra (ghi rõ tên lỗi, ví dụ `ValidationError`, `Http404`, `KeyError`).
  - Thay đổi dữ liệu bên ngoài (ghi vào cơ sở dữ liệu, sửa thuộc tính, gửi email).
- **Precondition**: điều kiện bắt buộc phải thỏa trước khi gọi unit (nếu có).
- **Thứ tự ưu tiên**: các dòng trong bảng Output phải phủ hết mọi trường hợp có thể xảy ra. Nếu nhiều dòng cùng thỏa một lúc, **dòng đứng trước được ưu tiên áp dụng**.
- **Ký hiệu thống nhất**:
  - `"rỗng"`: các giá trị mang nghĩa trống hoặc sai giống nhau khi unit kiểm tra (`None`, `""`, `[]`, `0`).
  - `"—"`: không áp dụng hoặc không cần tách thêm.
  - Rút gọn thông báo dài bằng `"…"` khi phần sau không làm đổi kết quả phân biệt.

---

# 3. ĐẦU VÀO

## 3.1. Thông tin unit
- Mã unit: `U033`
- Tên unit: `PretalxTable._apply_ordering`
- Loại: `phương thức`
- Vị trí: `src/pretalx/common/tables/table.py`, dòng `435`–`501` · Độ phức tạp (CC): `17`

## 3.2. Mã nguồn unit (giữ nguyên số dòng)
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

## 3.3. Ngữ cảnh liên quan đã trích lọc tự động
- Chữ ký: `def _apply_ordering(self, queryset, ordering)`
- Đường dẫn import: `pretalx.common.tables.table`
- Thuộc lớp: `PretalxTable(BaseTable)`
- Hàm khởi tạo của lớp: `def __init__(self, *args, event=None, user=None, has_update_permission=None, has_delete_permission=None, filterset=None, for_export=False, **kwargs)`
- Thuộc tính `self` được đọc/gán: `self._is_model_field`, `self.columns`
- Hàm/phương thức được gọi: `accessor_str.startswith`, `column.apply_custom_ordering`, `column.apply_function_ordering`, `field.startswith`, `hasattr`, `order_by_fields.append`, `order_by_fields.extend`, `queryset.order_by`, `self._is_model_field`, `str`

---

# 4. YÊU CẦU ĐỐI VỚI ĐẶC TẢ

1. Mô tả **unit làm gì**, tuyệt đối **không** nhắc tới số dòng lệnh, tên biến tạm bên trong hàm, hay câu lệnh `if`/`else`.
2. Liệt kê **đầy đủ** các biến đầu vào truyền từ bên ngoài vào bảng **Input** (kèm đúng kiểu dữ liệu); **không** đưa biến cục bộ khai báo bên trong thân hàm vào bảng Input.
3. Mỗi dòng ở bảng **Output** phải rõ điều kiện và rõ kết quả; không viết chung chung như *"xử lý bình thường"* hay *"tùy trường hợp"*.
4. Nếu khi đọc mã phát hiện **điểm bất thường nghi ngờ có lỗi** (ví dụ: không kiểm tra giá trị `None`, có thể văng lỗi `KeyError`/`TypeError`, hoặc xử lý trái với thông báo mô tả), ghi rõ vào mục **Ghi chú**.
5. Viết tiếng Việt rõ ràng, mạch lạc; giữ nguyên tên biến/trường/lỗi của Python trong cặp dấu `` `...` ``.

---

# 5. CÁC BƯỚC THỰC HIỆN

1. Đọc chữ ký hàm, toàn bộ mã nguồn ở mục 3.2 và ngữ cảnh ở mục 3.3.
2. Ghi lại mọi nguồn dữ liệu unit đọc vào để lập bảng **Input** và chia rõ miền giá trị của từng nguồn.
3. Lần theo logic từ trên xuống dưới để lập bảng **Output** gồm từng điều kiện và kết quả tương ứng theo đúng thứ tự ưu tiên.
4. Kiểm tra lại xem còn tổ hợp đầu vào nào bị sót hoặc trùng lặp không; ghi các lưu ý hoặc lỗi nghi ngờ vào mục **Ghi chú**.

---

# 6. KẾT QUẢ CẦN TRẢ VỀ

Trình bày đúng mẫu sau:

### U033 `PretalxTable._apply_ordering`
`common/tables/table.py:435-501` · phương thức · CC 17

**Input**

| Tên | Nguồn | Kiểu | Miền giá trị |
|---|---|---|---|
| ... | ... | ... | ... |

**Output**: <kiểu trả về hoặc mô tả ngắn>

| Điều kiện | Kết quả |
|---|---|
| ... | ... |

**Precondition / Ghi chú** (chỉ ghi nếu có Precondition, điểm bất thường, hoặc tác dụng phụ):
- ...

---

# 7. LƯU Ý

- Chỉ suy luận từ mã nguồn và ngữ cảnh được cấp ở mục 3; không tự đoán thêm chức năng không có trong mã.
- Không tham khảo hoặc nhắc tới bộ test có sẵn của dự án (`src/tests/`).
