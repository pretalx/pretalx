# Bộ kiểm thử Hộp đen hợp nhất — V2-172 (`send_transient`)

- **File nguồn:** `src/pretalx/mail/domain/send.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_172_send_transient.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `mail._state.adding`, `mail.to`, `force_global_backend & mail.event`, `trạng thái broker (apply_async)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `mail._state.adding` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: True (mail chưa lưu CSDL) → tiếp tục gửi | P2: False (mail đã lưu CSDL) → RuntimeError | không có biên số – chỉ phân hoạch |
| `mail.to` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: có ≥1 người nhận hợp lệ sau to_recipients → lên lịch gửi | P2: rỗng / không có người nhận → ValueError | không có biên số – chỉ phân hoạch |
| `force_global_backend & mail.event` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: force_global_backend=False, có mail.event → event_id=mail.event.pk; P2: force_global_backend=True, có mail.event → event_id=None; P3: force_global_backend=False, mail.event=None → event_id=None | không có | không có biên số – chỉ phân hoạch |
| `trạng thái broker (apply_async)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: lên lịch thành công → gán mail.sent, mail.state = SENT | P2: ném OSError hoặc OperationalError → ghi logger.exception, không đổi mail.sent/mail.state | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-172-BB-01` | Phân hoạch | adding: P2 | mail._state.adding = False | send_transient(mail) | Ném RuntimeError('send_transient must not be called on a persisted mail') | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-02` | Phân hoạch | adding: P1; mail.to: P2 | mail._state.adding = True, mail.to = '' | send_transient(mail) | Ném ValueError('send_transient called with empty mail.to') | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-03` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend & event: P1; broker: P1 | mail.event = Event(pk=7) | send_transient(mail, force_global_backend=False) | Gọi apply_async với event_id=7, ignore_result=True; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-04` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend & event: P2; broker: P1 | mail.event = Event(pk=7) | send_transient(mail, force_global_backend=True) | Gọi apply_async với event_id=None; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-05` | Phân hoạch | adding: P1; mail.to: P1; force_global_backend & event: P3; broker: P1 | mail.event = None | send_transient(mail) | Gọi apply_async với event_id=None; gán mail.sent và mail.state == QueuedMailStates.SENT | Đúng như kết quả mong đợi | **Pass** |
| `V2-172-BB-06` | Phân hoạch | adding: P1; mail.to: P1; broker: P2 | apply_async ném OperationalError | send_transient(mail) | Ghi logger.exception, trả về None, mail.sent vẫn là None và mail.state không đổi thành SENT | Đúng như kết quả mong đợi | **Pass** |
