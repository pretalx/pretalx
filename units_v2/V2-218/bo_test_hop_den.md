# Kiểm thử Hộp đen hợp nhất — V2-218 (`AnswerOptionViewSet.perform_destroy`)

- **File nguồn:** `src/pretalx/api/views/question.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_218_AnswerOptionViewSet_perform_destroy.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Instance | P1: tùy chọn chưa dùng trong câu trả lời (instance.answers.exists() == False) | P2: tùy chọn đã dùng trong câu trả lời (instance.answers.exists() == True) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-218-BB-01` | Phân hoạch | instance: P1 | instance.answers.exists() trả về False; stub transaction.atomic và super().perform_destroy | view.perform_destroy(option_obj) | Mở transaction.atomic(), gọi option_obj.logged_actions().delete() rồi trả về kết quả super().perform_destroy(option_obj) | Đúng như kết quả mong đợi | **Pass** |
| `V2-218-BB-02` | Phân hoạch | instance: P2 | instance.answers.exists() trả về True; stub transaction.atomic và super().perform_destroy | view.perform_destroy(option_obj) | Ném ValidationError("You cannot delete an option object that has been used in answers."); không xóa log và không gọi super().perform_destroy | Đúng như kết quả mong đợi | **Pass** |
