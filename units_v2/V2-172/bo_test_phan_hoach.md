# V2-172 · `send_transient` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/send.py` (dòng 111–153)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_172_send_transient.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``mail._state.adding``, ``mail.to``, ``force_global_backend` & `mail.event``, `trạng thái broker (`apply_async`)`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `mail._state.adding` | P1: `True` (mail chưa lưu CSDL) → tiếp tục gửi | P2: `False` (mail đã lưu CSDL) → `RuntimeError` | không có biên số – chỉ phân hoạch |
| `mail.to` | P1: có ≥1 người nhận hợp lệ sau `to_recipients` → lên lịch gửi | P2: rỗng / không có người nhận → `ValueError` | không có biên số – chỉ phân hoạch |
| `force_global_backend` & `mail.event` | P1: `force_global_backend=False`, có `mail.event` → `event_id=mail.event.pk`; P2: `force_global_backend=True`, có `mail.event` → `event_id=None`; P3: `force_global_backend=False`, `mail.event=None` → `event_id=None` | không có | không có biên số – chỉ phân hoạch |
| trạng thái broker (`apply_async`) | P1: lên lịch thành công → gán `mail.sent`, `mail.state = SENT` | P2: ném `OSError` hoặc `OperationalError` → ghi `logger.exception`, không đổi `mail.sent`/`mail.state` | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-172-BB-01 | `adding`: P2 | `mail._state.adding = False` | `send_transient(mail)` | Ném `RuntimeError("send_transient must not be called on a persisted mail")` | Đúng như kết quả mong đợi | Pass |
| V2-172-BB-02 | `adding`: P1; `mail.to`: P2 | `mail._state.adding = True`, `mail.to = ""` | `send_transient(mail)` | Ném `ValueError("send_transient called with empty mail.to")` | Đúng như kết quả mong đợi | Pass |
| V2-172-BB-03 | `adding`: P1; `mail.to`: P1; `force_global_backend & event`: P1; broker: P1 | `mail.event = Event(pk=7)` | `send_transient(mail, force_global_backend=False)` | Gọi `apply_async` với `event_id=7`, `ignore_result=True`; gán `mail.sent` và `mail.state == QueuedMailStates.SENT` | Đúng như kết quả mong đợi | Pass |
| V2-172-BB-04 | `adding`: P1; `mail.to`: P1; `force_global_backend & event`: P2; broker: P1 | `mail.event = Event(pk=7)` | `send_transient(mail, force_global_backend=True)` | Gọi `apply_async` với `event_id=None`; gán `mail.sent` và `mail.state == QueuedMailStates.SENT` | Đúng như kết quả mong đợi | Pass |
| V2-172-BB-05 | `adding`: P1; `mail.to`: P1; `force_global_backend & event`: P3; broker: P1 | `mail.event = None` | `send_transient(mail)` | Gọi `apply_async` với `event_id=None`; gán `mail.sent` và `mail.state == QueuedMailStates.SENT` | Đúng như kết quả mong đợi | Pass |
| V2-172-BB-06 | `adding`: P1; `mail.to`: P1; broker: P2 | `apply_async` ném `OperationalError` | `send_transient(mail)` | Ghi `logger.exception`, trả về `None`, `mail.sent` vẫn là `None` và `mail.state` không đổi thành `SENT` | Đúng như kết quả mong đợi | Pass |
