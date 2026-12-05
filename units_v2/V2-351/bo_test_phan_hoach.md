# U380 · `SubmissionDelete.action_object_name` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/submission.py` (dòng 331–334)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U380_SubmissionDelete_action_object_name.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `use_confirm_dialog (HX-Request và HX-Target)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| use_confirm_dialog (HX-Request và HX-Target) | D1: HX-Request có và target=='dialog-action-confirm-content' | D2: không có HX-Request; D3: có HX-Request nhưng target khác | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U380-BB-01 | use_confirm_dialog: D1 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET delete với header HX-Request: true, HX-Target: dialog-action-confirm-content | 'My Talk' (submission.title) | Đúng như kết quả mong đợi | Pass |
| U380-BB-02 | use_confirm_dialog: D2 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET delete thông thường | '' (chuỗi rỗng) | Đúng như kết quả mong đợi | Pass |
| U380-BB-03 | use_confirm_dialog: D3 | user orga quyền state_change_submission; submission ABC title 'My Talk' | GET với HX-Request: true, HX-Target: main | '' | Đúng như kết quả mong đợi | Pass |
