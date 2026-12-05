# Bộ kiểm thử Hộp đen hợp nhất — V2-328 (`SubmissionTypeView.delete_handler`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_328_SubmissionTypeView_delete_handler.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.object (trạng thái xóa được)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.object (trạng thái xóa được)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có thể xóa (can_delete_submission_type -> True) và super().delete_handler thành công → trả về kết quả super().delete_handler; P2: không thể xóa (can_delete_submission_type -> False) → messages.error + self.delete_view | P3: can_delete_submission_type -> True nhưng super().delete_handler phát sinh ProtectedError (race condition) → messages.error + self.delete_view | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-328-BB-01` | Phân hoạch | self.object: P1 | can_delete_submission_type -> True; super().delete_handler -> ok_resp | view.delete_handler(request, pk=1) | Trả về ok_resp, không gọi messages.error, không gọi self.delete_view | Đúng như kết quả mong đợi | **Pass** |
| `V2-328-BB-02` | Phân hoạch | self.object: P2 | can_delete_submission_type -> False; self.delete_view -> err_resp | view.delete_handler(request, pk=1) | Gọi messages.error(request, ...) và trả về err_resp, không gọi super().delete_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-328-BB-03` | Phân hoạch | self.object: P3 | can_delete_submission_type -> True; super().delete_handler phát sinh ProtectedError | view.delete_handler(request, pk=1) | Bắt ProtectedError, gọi messages.error(request, ...) và trả về self.delete_view(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
