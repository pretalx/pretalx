# Bộ kiểm thử Hộp đen hợp nhất — V2-222 (`SubmissionTypeViewSet.perform_destroy`)

- **File nguồn:** `src/pretalx/api/views/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_222_SubmissionTypeViewSet_perform_destroy.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `instance (trạng thái cho phép xoá & ràng buộc DB)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `instance (trạng thái cho phép xoá & ràng buộc DB)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: can_delete_submission_type(instance) == True và super().perform_destroy thành công → xoá thành công | P2: can_delete_submission_type(instance) == False → ValidationError; P3: can_delete_submission_type(instance) == True nhưng super().perform_destroy ném ProtectedError → ValidationError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-222-BB-01` | Phân hoạch | instance: P1 | can_delete_submission_type trả về True; super().perform_destroy không lỗi | perform_destroy(instance) | Gọi super().perform_destroy(instance), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-222-BB-02` | Phân hoạch | instance: P2 | can_delete_submission_type trả về False | perform_destroy(instance) | Ném ValidationError("This session type is in use in a proposal and cannot be deleted."), không gọi super().perform_destroy | Đúng như kết quả mong đợi | **Pass** |
| `V2-222-BB-03` | Phân hoạch | instance: P3 | can_delete_submission_type trả về True; super().perform_destroy ném ProtectedError | perform_destroy(instance) | Ném ValidationError("This session type is in use in a proposal and cannot be deleted.") | Đúng như kết quả mong đợi | **Pass** |
