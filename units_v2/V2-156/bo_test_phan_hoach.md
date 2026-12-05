# V2-156 · `FunctionOrderMixin.apply_function_ordering` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 87–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``self.order_function_lookup``, ``descending``, ``queryset``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``self.order_function_lookup``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `self.order_function_lookup` | P1: dict rỗng `{}` → không annotate, trả về `(queryset, [])`; P2: dict có tên trường đơn (không chứa `__`); P3: dict có tên trường chứa `__` (VD: `speaker__name` → `_sort_speaker_name`) | Không có | số phần tử của `order_function_lookup`: 0 (min), 1 (min+1), 2 (nhiều phần tử) |
| `descending` | P1: `False` → khóa sắp xếp không có dấu `-`; P2: `True` → khóa sắp xếp có tiền tố `-` | Không có | không có biên (`bool`) |
| `queryset` | P1: đối tượng có phương thức `.annotate(**kwargs)` | Không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-156-BB-01 | `order_function_lookup`: P1 (`{}`); `descending`: P1 (`False`) | `self.order_function_lookup = {}` | `apply_function_ordering(self, qs, False)` | `(qs, [])`, không gọi `annotate` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-02 | `order_function_lookup`: P2 (trường đơn); `descending`: P1 (`False`) | `self.order_function_lookup = {'title': fn}` | `apply_function_ordering(self, qs, False)` | Annotate `_sort_title=fn`, trả về `(annotated_qs, ['_sort_title'])` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-03 | `order_function_lookup`: P2 (trường đơn); `descending`: P2 (`True`) | `self.order_function_lookup = {'title': fn}` | `apply_function_ordering(self, qs, True)` | Annotate `_sort_title=fn`, trả về `(annotated_qs, ['-_sort_title'])` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-04 | `order_function_lookup`: P3 (chứa `__`); `descending`: P1 (`False`) | `self.order_function_lookup = {'speaker__name': fn}` | `apply_function_ordering(self, qs, False)` | Annotate `_sort_speaker_name=fn`, trả về `(annotated_qs, ['_sort_speaker_name'])` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-05 | `order_function_lookup`: P3 (chứa `__`); `descending`: P2 (`True`) | `self.order_function_lookup = {'a__b__c': fn}` | `apply_function_ordering(self, qs, True)` | Annotate `_sort_a_b_c=fn`, trả về `(annotated_qs, ['-_sort_a_b_c'])` | Đúng như kết quả mong đợi | Pass |
