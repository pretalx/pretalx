# Kiểm thử Hộp đen hợp nhất — V2-340 (`ComposeMailBaseView.handle_task_success`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_340_ComposeMailBaseView_handle_task_success.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số email tạo thất bại (`result["render_failures"]`) | Số nguyên (bước nhảy 1) | 5 | 0 (không cảnh báo, không thể < 0); 1 (cảnh báo số ít); 2 (cảnh báo số nhiều) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Yêu cầu HTTP (request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Yêu cầu HTTP (request) | P1: đối tượng yêu cầu HTTP hợp lệ | Không có |
| Giá trị lỗi kết xuất trong kết quả (result) | P1: không có khóa hoặc bằng 0; P2: bằng 1 (cảnh báo số ít); P3: từ 2 trở lên (cảnh báo số nhiều) | Không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-340-BB-01` | Phân hoạch | result: P1 (không có key "render_failures") | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {}) | Gọi super().handle_task_success(request, {}), không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-02` | Phân hoạch | result: P1 (render_failures == 0) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 0}) | Gọi super().handle_task_success, không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-03` | Phân hoạch | result: P2 (render_failures == 1) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 1}) | Gọi super().handle_task_success và messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-04` | Phân hoạch | result: P3 (render_failures >= 2) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 5}) | Gọi super().handle_task_success và messages.warning(request, "Could not generate 5 emails, most likely because their sessions have not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-05` | Biên | render_failures = 0 (biên không cảnh báo, P1) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 0}) | Không gọi messages.warning | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-06` | Cận biên | render_failures = 1 (cận biên trên của 0 / biên số ít, P2) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 1}) | Gọi messages.warning(request, "Could not generate one email, most likely because the session has not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-340-BB-07` | Cận biên | render_failures = 2 (cận biên trên của 1 / biên số nhiều, P3) | Stub super().handle_task_success và messages.warning | view.handle_task_success(request, {"render_failures": 2}) | Gọi messages.warning(request, "Could not generate 2 emails, most likely because their sessions have not been scheduled yet.") | Đúng như kết quả mong đợi | **Pass** |
