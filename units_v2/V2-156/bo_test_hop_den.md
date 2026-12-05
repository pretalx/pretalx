# Bộ kiểm thử Hộp đen hợp nhất — V2-156 (`FunctionOrderMixin.apply_function_ordering`)

- **File nguồn:** `src/pretalx/common/tables/columns.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.order_function_lookup` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số phần tử của `order_function_lookup`: 0 (min), 1 (min+1), 2 (nhiều phần tử).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `descending`, `queryset`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.order_function_lookup` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: dict rỗng {} → không annotate, trả về (queryset, []); P2: dict có tên trường đơn; P3: dict có tên trường chứa '__' | Không có | số phần tử của `order_function_lookup`: 0 (min), 1 (min+1), 2 (nhiều phần tử) |
| `descending` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: False → không có tiền tố '-'; P2: True → có tiền tố '-' | Không có | Không có biên số – chỉ phân hoạch |
| `queryset` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: đối tượng có phương thức annotate(**kwargs) | Không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-156-BB-01` | Phân hoạch | order_function_lookup: P1 ({}); descending: P1 | self.order_function_lookup = {} | apply_function_ordering(self, qs, False) | (qs, []), không gọi annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-02` | Phân hoạch | order_function_lookup: P2; descending: P1 | self.order_function_lookup = {'title': fn} | apply_function_ordering(self, qs, False) | Annotate _sort_title=fn, trả về (annotated_qs, ['_sort_title']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-03` | Phân hoạch | order_function_lookup: P2; descending: P2 | self.order_function_lookup = {'title': fn} | apply_function_ordering(self, qs, True) | Annotate _sort_title=fn, trả về (annotated_qs, ['-_sort_title']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-04` | Phân hoạch | order_function_lookup: P3 (chứa '__'); descending: P1 | self.order_function_lookup = {'speaker__name': fn} | apply_function_ordering(self, qs, False) | Annotate _sort_speaker_name=fn, trả về (annotated_qs, ['_sort_speaker_name']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-05` | Phân hoạch | order_function_lookup: P3 (chứa '__'); descending: P2 | self.order_function_lookup = {'a__b__c': fn} | apply_function_ordering(self, qs, True) | Annotate _sort_a_b_c=fn, trả về (annotated_qs, ['-_sort_a_b_c']) | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-06` | Biên | len(order_function_lookup) = 0 (min, vòng lặp 0 lần) | self.order_function_lookup = {} | apply_function_ordering(self, qs, True) | (qs, []), 0 lần gọi annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-07` | Cận biên | len(order_function_lookup) = 1 (min+1, vòng lặp 1 lần) | self.order_function_lookup = {'name': fn1} | apply_function_ordering(self, qs, False) | order_keys == ['_sort_name'], 1 lần gọi annotate | Đúng như kết quả mong đợi | **Pass** |
| `V2-156-BB-08` | Cận biên | len(order_function_lookup) = 2 (nhiều phần tử, vòng lặp 2 lần) | self.order_function_lookup = {'first': fn1, 'second__val': fn2} | apply_function_ordering(self, qs, True) | order_keys == ['-_sort_first', '-_sort_second_val'], 2 lần gọi annotate | Đúng như kết quả mong đợi | **Pass** |
