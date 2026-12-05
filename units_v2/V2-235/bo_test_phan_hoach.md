# V2-235 · `check_postgres_version_deploy` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/checks.py` (dòng 219–222)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_235_check_postgres_version_deploy.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``app_configs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``app_configs``) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `app_configs` | P1: `None` → gọi `_postgres_version_messages()`; P2: danh sách rỗng `[]` → gọi `_postgres_version_messages()`; P3: danh sách không rỗng `[cfg1, ...]` → trả về `[]` | không có | độ dài danh sách `app_configs`: 0 (`[]`, biên) vs 1 (`[cfg1]`, cận biên) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-235-BB-01 | `app_configs`: P1 (`None`) | `_postgres_version_messages()` trả về `[Warning("pretalx.W007")]` | `check_postgres_version_deploy(None)` | Trả về `[Warning("pretalx.W007")]` | Đúng như kết quả mong đợi | Pass |
| V2-235-BB-02 | `app_configs`: P2 (`[]`) | `_postgres_version_messages()` trả về `[Warning("pretalx.W007")]` | `check_postgres_version_deploy([])` | Trả về `[Warning("pretalx.W007")]` | Đúng như kết quả mong đợi | Pass |
| V2-235-BB-03 | `app_configs`: P3 (không rỗng) | `_postgres_version_messages()` trả về `[Warning("pretalx.W007")]` | `check_postgres_version_deploy(["app1", "app2"])` | Trả về `[]` và không gọi `_postgres_version_messages()` | Đúng như kết quả mong đợi | Pass |
