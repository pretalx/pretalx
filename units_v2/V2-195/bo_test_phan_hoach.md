# V2-195 · `ReviewCountFilter.filter` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/submission/interfaces/filters.py` (dòng 343–349)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_195_ReviewCountFilter_filter.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``value` (unpack `low, high`)`, ``low` (phần tử 1 của `value`)`, ``high` (phần tử 2 của `value`, so với `self.max_count`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``value` (unpack `low, high`)`, ``low` (phần tử 1 của `value`)`, ``high` (phần tử 2 của `value`, so với `self.max_count`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `value` (unpack `low, high`) | P1: tuple 2 phần tử `(low, high)` | P2: không phải iterable (VD `None` → `TypeError`); P3: độ dài != 2 (VD `(1,)` → `ValueError`) | xem `low` và `high` |
| `low` (phần tử 1 của `value`) | P1: `low > 0` (truthy → lọc `review_count__gte=low`); P2: `low == 0` hoặc `None` (falsy → không lọc cận dưới) | không có | `0` (biên), `1` (cận biên trên) |
| `high` (phần tử 2 của `value`, so với `self.max_count`) | P1: `high is not None` và `high < self.max_count` (lọc `review_count__lte=high`); P2: `high is None`; P3: `high >= self.max_count` (không lọc cận trên) | không có | `0`, `max_count - 1`, `max_count`, `max_count + 1` |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-195-BB-01 | value: P1; low: P1; high: P1 | `self.max_count = 10`, stub `qs` | `filter(qs, (2, 7))` | Gọi `qs.filter(review_count__gte=2)` rồi `.filter(review_count__lte=7)` và trả về `qs` kết quả | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-02 | value: P1; low: P1; high: P2 | `self.max_count = 10`, stub `qs` | `filter(qs, (3, None))` | Chỉ gọi `qs.filter(review_count__gte=3)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-03 | value: P1; low: P2; high: P1 | `self.max_count = 10`, stub `qs` | `filter(qs, (None, 5))` | Chỉ gọi `qs.filter(review_count__lte=5)` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-04 | value: P1; low: P2; high: P3 | `self.max_count = 10`, stub `qs` | `filter(qs, (0, 15))` | Không gọi `qs.filter(...)`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-05 | value: P2 | `self.max_count = 10`, stub `qs` | `filter(qs, None)` | Phát sinh `TypeError` khi unpack `value` | Đúng như kết quả mong đợi | Pass |
| V2-195-BB-06 | value: P3 | `self.max_count = 10`, stub `qs` | `filter(qs, (1,))` | Phát sinh `ValueError` khi unpack `value` | Đúng như kết quả mong đợi | Pass |
