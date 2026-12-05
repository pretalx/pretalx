# V2-156 · `FunctionOrderMixin.apply_function_ordering` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/tables/columns.py` (dòng 87–103)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_156_FunctionOrderMixin_apply_function_ordering.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.order_function_lookup``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): ``descending``, ``queryset``.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.order_function_lookup`` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | số phần tử của `order_function_lookup`: 0 (min), 1 (min+1), 2 (nhiều phần tử) | Xét biên mạnh (OFAT) |
| ``descending`` | datetime (YYYY-MM-DD HH:MM:SS) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| ``queryset`` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-156-BB-06 | Biên | `len(order_function_lookup) = 0` (min, vòng lặp 0 lần) | `self.order_function_lookup = {}` | `apply_function_ordering(self, qs, True)` | `(qs, [])`, 0 lần gọi `annotate` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-07 | Cận biên | `len(order_function_lookup) = 1` (min+1, vòng lặp 1 lần) | `self.order_function_lookup = {'name': fn1}` | `apply_function_ordering(self, qs, False)` | `order_keys == ['_sort_name']`, 1 lần gọi `annotate` | Đúng như kết quả mong đợi | Pass |
| V2-156-BB-08 | Cận biên | `len(order_function_lookup) = 2` (nhiều phần tử, vòng lặp 2 lần) | `self.order_function_lookup = {'first': fn1, 'second__val': fn2}` | `apply_function_ordering(self, qs, True)` | `order_keys == ['-_sort_first', '-_sort_second_val']`, 2 lần gọi `annotate` nối tiếp | Đúng như kết quả mong đợi | Pass |
