# V2-132 · `PretalxSerializer.get_with_fallback` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/serializers/mixins.py` (dòng 117–126)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_132_PretalxSerializer_get_with_fallback.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``data` & `key``, ``self.instance``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `data` & `key` | P1: `key` có trong `data` với giá trị khác rỗng; P2: `key` có trong `data` với giá trị falsy (`None`/`""`/`0`); P3: `key` không có trong `data` | Không áp dụng | không có biên số – chỉ phân hoạch |
| `self.instance` | P1: khác `None` và có thuộc tính `key`; P2: khác `None` nhưng không có thuộc tính `key`; P3: `None` | Không áp dụng | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-132-BB-01 | `data`/`key`: P1; `self.instance`: P1 | `self.instance = SimpleNamespace(title="Old")` | `get_with_fallback({"title": "New"}, "title")` | `"New"` (ưu tiên `data`) | Đúng như kết quả mong đợi | Pass |
| V2-132-BB-02 | `data`/`key`: P2 (giá trị falsy); `self.instance`: P1 | `self.instance = SimpleNamespace(title="Old")` | `get_with_fallback({"title": None}, "title")` | `None` (không fallback về `"Old"`) | Đúng như kết quả mong đợi | Pass |
| V2-132-BB-03 | `data`/`key`: P3; `self.instance`: P1 | `self.instance = SimpleNamespace(title="Old")` | `get_with_fallback({}, "title")` | `"Old"` | Đúng như kết quả mong đợi | Pass |
| V2-132-BB-04 | `data`/`key`: P3; `self.instance`: P2 | `self.instance = SimpleNamespace(other=1)` | `get_with_fallback({}, "title")` | `None` | Đúng như kết quả mong đợi | Pass |
| V2-132-BB-05 | `data`/`key`: P3; `self.instance`: P3 (`None`) | `self.instance = None` | `get_with_fallback({}, "title")` | `None` | Đúng như kết quả mong đợi | Pass |
