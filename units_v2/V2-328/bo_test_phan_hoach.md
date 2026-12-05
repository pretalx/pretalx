# V2-328 · `SubmissionTypeView.delete_handler` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/cfp.py` (dòng 651–665)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_328_SubmissionTypeView_delete_handler.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `self.object (trạng thái xóa được)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| self.object (trạng thái xóa được) | P1: có thể xóa (`can_delete_submission_type -> True`) và `super().delete_handler` thành công → trả về kết quả `super().delete_handler`; P2: không thể xóa (`can_delete_submission_type -> False`) → `messages.error` + `self.delete_view` | P3: `can_delete_submission_type -> True` nhưng `super().delete_handler` phát sinh `ProtectedError` (race condition) → `messages.error` + `self.delete_view` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-328-BB-01 | self.object: P1 | `can_delete_submission_type -> True`; `super().delete_handler -> ok_resp` | `view.delete_handler(request, pk=1)` | Trả về `ok_resp`, không gọi `messages.error`, không gọi `self.delete_view` | Đúng như kết quả mong đợi | Pass |
| V2-328-BB-02 | self.object: P2 | `can_delete_submission_type -> False`; `self.delete_view -> err_resp` | `view.delete_handler(request, pk=1)` | Gọi `messages.error(request, ...)` và trả về `err_resp`, không gọi `super().delete_handler` | Đúng như kết quả mong đợi | Pass |
| V2-328-BB-03 | self.object: P3 | `can_delete_submission_type -> True`; `super().delete_handler` phát sinh `ProtectedError` | `view.delete_handler(request, pk=1)` | Bắt `ProtectedError`, gọi `messages.error(request, ...)` và trả về `self.delete_view(request, pk=1)` | Đúng như kết quả mong đợi | Pass |
