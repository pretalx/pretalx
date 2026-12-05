# Kiểm thử Hộp đen hợp nhất — V2-328 (`SubmissionTypeView.delete_handler`)

- **File nguồn:** `src/pretalx/orga/views/cfp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_328_SubmissionTypeView_delete_handler.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.object (trạng thái xóa được) | P1: có thể xóa (can_delete_submission_type -> True) và super().delete_handler thành công → trả về kết quả super().delete_handler; P2: không thể xóa (can_delete_submission_type -> False) → messages.error + self.delete_view | P3: can_delete_submission_type -> True nhưng super().delete_handler phát sinh ProtectedError (race condition) → messages.error + self.delete_view |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-328-BB-01` | Phân hoạch | self.object: P1 | can_delete_submission_type -> True; super().delete_handler -> ok_resp | view.delete_handler(request, pk=1) | Trả về ok_resp, không gọi messages.error, không gọi self.delete_view | Đúng như kết quả mong đợi | **Pass** |
| `V2-328-BB-02` | Phân hoạch | self.object: P2 | can_delete_submission_type -> False; self.delete_view -> err_resp | view.delete_handler(request, pk=1) | Gọi messages.error(request, ...) và trả về err_resp, không gọi super().delete_handler | Đúng như kết quả mong đợi | **Pass** |
| `V2-328-BB-03` | Phân hoạch | self.object: P3 | can_delete_submission_type -> True; super().delete_handler phát sinh ProtectedError | view.delete_handler(request, pk=1) | Bắt ProtectedError, gọi messages.error(request, ...) và trả về self.delete_view(request, pk=1) | Đúng như kết quả mong đợi | **Pass** |
