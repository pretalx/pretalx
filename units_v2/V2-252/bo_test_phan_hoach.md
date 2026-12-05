# V2-252 · `FetchModeMixin.get_queryset` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/common/models/managers.py` (dòng 13–17)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_252_FetchModeMixin_get_queryset.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``settings.FETCH_MODE_RAISE``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `settings.FETCH_MODE_RAISE` | P1: `True` (áp dụng `qs.fetch_mode(models.FETCH_RAISE)`); P2: `False` (giữ nguyên `qs`) | không có | không có biên số (kiểu bool) |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-252-BB-01 | FETCH_MODE_RAISE: P1 | `settings.FETCH_MODE_RAISE = True`, lớp cha trả về stub `qs` | `manager.get_queryset()` | Gọi `qs.fetch_mode(models.FETCH_RAISE)` và trả về kết quả từ `.fetch_mode` | Đúng như kết quả mong đợi | Pass |
| V2-252-BB-02 | FETCH_MODE_RAISE: P2 | `settings.FETCH_MODE_RAISE = False`, lớp cha trả về stub `qs` | `manager.get_queryset()` | Không gọi `qs.fetch_mode(...)`, trả về nguyên `qs` | Đúng như kết quả mong đợi | Pass |
