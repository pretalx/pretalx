# V2-195 · `ReviewCountFilter.filter` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 343–349)
- Test File: `kiemthu_tests/Unit_v2/bo_test_bien/test_V2_195_ReviewCountFilter_filter.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): ``value` (unpack `low, high`)`, ``low` (phần tử 1 của `value`)`, ``high` (phần tử 2 của `value`, so với `self.max_count`)`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): không có.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| ``value` (unpack `low, high`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | xem `low` và `high` | Xét biên mạnh (OFAT) |
| ``low` (phần tử 1 của `value`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `0` (biên), `1` (cận biên trên) | Xét biên mạnh (OFAT) |
| ``high` (phần tử 2 của `value`, so với `self.max_count`)` | int / số lượng phần tử (`ε = 1`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | `0`, `max_count - 1`, `max_count`, `max_count + 1` | Xét biên mạnh (OFAT) |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| V2-195-BB-07 | Biên | `low = 0` (biên falsy của `low`) | `self.max_count = 10`, stub `qs` | `filter(qs, (0, None))` | Không gọi `qs.filter`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-08 | Cận biên | `low = 1` (`0 + 1`, cận biên truthy của `low`) | `self.max_count = 10`, stub `qs` | `filter(qs, (1, None))` | Gọi `qs.filter(review_count__gte=1)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-09 | Biên | `high = 0` (biên dưới hợp lệ, `0 < max_count`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 0))` | Gọi `qs.filter(review_count__lte=0)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-10 | Cận biên | `high = 9` (`max_count - 1`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 9))` | Gọi `qs.filter(review_count__lte=9)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-11 | Biên | `high = 10` (`max_count`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 10))` | Không gọi `qs.filter`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-12 | Cận biên | `high = 11` (`max_count + 1`) | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 11))` | Không gọi `qs.filter`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
