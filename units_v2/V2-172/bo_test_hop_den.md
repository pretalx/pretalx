# Kiểm thử Hộp đen hợp nhất — V2-172 (`send_transient`)

- **File nguồn:** `src/pretalx/mail/domain/send.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_172_send_transient.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Trạng thái chưa lưu của email (mail._state.adding) | P1: True (email chưa lưu CSDL) → tiếp tục gửi | P2: False (email đã lưu CSDL) → ném RuntimeError |
| Người nhận email (mail.to) | P1: có ít nhất 1 địa chỉ hợp lệ sau to_recipients → lên lịch gửi | P2: rỗng hoặc không có địa chỉ hợp lệ → ném ValueError |
| Ép dùng cấu hình gửi toàn cục (force_global_backend) | P1: False (dùng cấu hình của mail.event nếu có); P2: True (luôn truyền event_id=None) | Không có |
| Sự kiện gắn với email (mail.event) | P1: có đối tượng sự kiện (có pk); P2: None (không gắn sự kiện → event_id=None) | Không có |
| Trạng thái hàng đợi gửi mail (apply_async) | P1: lên lịch thành công → cập nhật mail.sent và mail.state = SENT | P2: ném OSError hoặc OperationalError → ghi log lỗi và không đổi mail.sent hoặc mail.state |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-172-BB-01` | Phân hoạch | adding: P2 | mail._state.adding = False | send_transient(mail) | Ném RuntimeError('send_transient must not be called on a persisted mail') | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-02` | Phân hoạch | adding: P1; mail.to: P2 | mail._state.adding = True, mail.to = '' | send_transient(mail) | Ném ValueError('send_transient called with empty mail.to') | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-03` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend: P1; mail.event: P1; broker: P1 | mail.event = Event(pk=7) | send_transient(mail, force_global_backend=False) | Gọi apply_async với event_id=7, ignore_result=True; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-04` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend: P2; mail.event: P1; broker: P1 | mail.event = Event(pk=7) | send_transient(mail, force_global_backend=True) | Gọi apply_async với event_id=None; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-05` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend: P1; mail.event: P2; broker: P1 | mail.event = None | send_transient(mail) | Gọi apply_async với event_id=None; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-06` | Phân hoạch | adding: P1; mail.to: P1; broker: P2 | apply_async ném OperationalError | send_transient(mail) | Ghi logger.exception, trả về None, mail.sent vẫn là None và mail.state không đổi thành SENT | Đúng như kết quả mong đợi | **Pass** |
