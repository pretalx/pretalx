# V2-170 · `send_outbox_mails` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/queue.py` (dòng 175–194)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_170_send_outbox_mails.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)`, ``progress``, ``requestor``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (``mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `mail_pks` (số mail `DRAFT` khớp trong `event.queued_mails`) | P1: 0 mail khớp → trả về `{"count": 0}`; P2: ≥1 mail khớp, gửi thành công; P3: ≥1 mail khớp, có mail lỗi khi `send_draft` → ghi log và tiếp tục | không có | số lượng mail `DRAFT`: 0 (Biên), 1 (Cận biên), 2 (Cận biên) |
| `progress` | P1: `None` → không gọi callback; P2: callable `(current, total)` → gọi sau mỗi mail | không có | không có biên số – chỉ phân hoạch |
| `requestor` | P1: `None`; P2: đối tượng `User` → truyền xuống `send_draft(mail, requestor=requestor)` | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-170-BB-01 | `mail_pks`: P1; `progress`: P1; `requestor`: P1 | `event.queued_mails` không có mail `DRAFT` khớp | `send_outbox_mails(event=ev, mail_pks=[])` | Trả về `{"count": 0}`, không gọi `send_draft` | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-02 | `mail_pks`: P2; `progress`: P2; `requestor`: P2 | Có 2 mail `DRAFT` (pk 1, 2) | `send_outbox_mails(event=ev, mail_pks=[1, 2], requestor=user, progress=cb)` | Gọi `send_draft` 2 lần với `requestor=user`, gọi `cb(1, 2)` và `cb(2, 2)`, trả về `{"count": 2}` | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-03 | `mail_pks`: P3; `progress`: P2; `requestor`: P1 | Có 2 mail `DRAFT` (pk 10, 11); mail 10 ném `RuntimeError` khi `send_draft` | `send_outbox_mails(event=ev, mail_pks=[10, 11], progress=cb)` | Ghi `logger.exception` cho mail 10, vẫn gửi mail 11, gọi `cb(1, 2)` và `cb(2, 2)`, trả về `{"count": 2}` | Đúng như kết quả mong đợi | Pass |
| V2-170-BB-04 | `mail_pks`: P2; `progress`: P1; `requestor`: P1 | Có 1 mail `DRAFT` (pk 5) | `send_outbox_mails(event=ev, mail_pks=[5], progress=None)` | Gọi `send_draft(mail5, requestor=None)`, trả về `{"count": 1}` | Đúng như kết quả mong đợi | Pass |
