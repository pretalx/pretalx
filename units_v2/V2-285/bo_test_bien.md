# V2-285 · `LargeResultSetPage.end_index` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/common/views/pagination.py` (dòng 28–31)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_285_LargeResultSetPage_end_index.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``self.object_list``, ``self.start_index()``.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``self.object_list`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `len(self.object_list)`: 0 (biên dưới), 1 (cận biên), 2 (cận biên +1) | Xét biên mạnh (OFAT) |
| ``self.start_index()`` | datetime (YYYY-MM-DD HH:MM:SS) (`ε = 1 giây`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `start_index()`: 1 (biên dưới trang 1), 2 (cận biên) | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-285-BB-04 | Biên | `len(self.object_list) == 0` (min, P1) | `start_index() = 1` | `object_list = []` | Trả về `0` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-05 | Cận biên | `len(self.object_list) == 1` (min+1, P2), `start_index() == 1` (biên dưới) | `start_index() = 1` | `object_list = ["item1"]` | Trả về `1` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-06 | Cận biên | `len(self.object_list) == 1` (min+1, P2), `start_index() == 2` (min+1) | `start_index() = 2` | `object_list = ["item1"]` | Trả về `2` | Đúng như kết quả mong đợi | Pass |
| V2-285-BB-07 | Cận biên | `len(self.object_list) == 2` (min+2, P2), `start_index() == 1` | `start_index() = 1` | `object_list = ["item1", "item2"]` | Trả về `2` | Đúng như kết quả mong đợi | Pass |
