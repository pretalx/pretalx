# Kiểm thử Hộp đen hợp nhất — V2-222 (`SubmissionTypeViewSet.perform_destroy`)

- **File nguồn:** `src/pretalx/api/views/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_222_SubmissionTypeViewSet_perform_destroy.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Điều kiện cho phép xóa (can_delete_submission_type) | P1: được phép xóa (True) → tiếp tục xóa trong CSDL | P2: đang được sử dụng trong bài nộp (False) → ném ValidationError |
| Kết quả xóa trong CSDL (super().perform_destroy) | P1: xóa thành công (không lỗi) → trả về None | P2: vi phạm ràng buộc khóa ngoại (ProtectedError) → ném ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-222-BB-01` | Phân hoạch | điều kiện xóa: P1; kết quả xóa CSDL: P1 | can_delete_submission_type trả về True; super().perform_destroy không lỗi | perform_destroy(instance) | Gọi super().perform_destroy(instance), trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-222-BB-02` | Phân hoạch | điều kiện xóa: P2 (False) | can_delete_submission_type trả về False | perform_destroy(instance) | Ném ValidationError("This session type is in use in a proposal and cannot be deleted."), không gọi super().perform_destroy | Đúng như kết quả mong đợi | **Pass** |
| `V2-222-BB-03` | Phân hoạch | điều kiện xóa: P1; kết quả xóa CSDL: P2 (ProtectedError) | can_delete_submission_type trả về True; super().perform_destroy ném ProtectedError | perform_destroy(instance) | Ném ValidationError("This session type is in use in a proposal and cannot be deleted.") | Đúng như kết quả mong đợi | **Pass** |
