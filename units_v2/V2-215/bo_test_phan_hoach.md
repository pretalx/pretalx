# V2-215 · `SubmitterAccessCodeViewSet.perform_destroy` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/api/views/access_code.py` (dòng 51–56)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_215_SubmitterAccessCodeViewSet_perform_destroy.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``instance``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `instance` | P1: mã truy cập chưa sử dụng (`can_delete_access_code(instance) == True`) | P2: mã truy cập đã sử dụng (`can_delete_access_code(instance) == False`) → `ValidationError` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-215-BB-01 | instance: P1 | Stub `can_delete_access_code` trả về `True`, stub `super().perform_destroy` | `view.perform_destroy(code_obj)` | Gọi `super().perform_destroy(code_obj)`, trả về `None` | Đúng như kết quả mong đợi | Pass |
| V2-215-BB-02 | instance: P2 | Stub `can_delete_access_code` trả về `False`, stub `super().perform_destroy` | `view.perform_destroy(code_obj)` | Ném `ValidationError("You cannot delete an access code that has been used already.")` và không gọi `super().perform_destroy` | Đúng như kết quả mong đợi | Pass |
