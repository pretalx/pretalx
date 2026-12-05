# V2-234 · `NamespacedCache.get_many` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/cache.py` (dòng 45–50)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_234_NamespacedCache_get_many.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``keys``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``keys``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `keys` | P1: danh sách rỗng `[]`; P2: danh sách không rỗng có khóa tồn tại trong cache; P3: danh sách có khóa không tồn tại (cache miss hoàn toàn hoặc một phần) | không có | độ dài `keys` / số phần tử trả về từ cache: 0 (biên), 1 (cận biên), 2 (nhiều phần tử) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-234-BB-01 | `keys`: P1 | `cache` không có dữ liệu cho khóa rỗng | `ns_cache.get_many([])` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BB-02 | `keys`: P2 | `cache` chứa `ns:a -> "1"`, `ns:b -> "2"` | `ns_cache.get_many(["a", "b"])` | Trả về `{"a": "1", "b": "2"}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BB-03 | `keys`: P3 | `cache` chỉ chứa `ns:a -> "1"` (thiếu `b`) | `ns_cache.get_many(["a", "b"])` | Trả về `{"a": "1"}` | Đúng như kết quả mong đợi | Pass |
| V2-234-BB-04 | `keys`: P3 (miss toàn bộ) | `cache` không chứa khóa nào trong `keys` | `ns_cache.get_many(["x", "y"])` | Trả về `{}` | Đúng như kết quả mong đợi | Pass |
