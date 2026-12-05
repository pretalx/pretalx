# U354 · `deliver_payload` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 202–238)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U354_deliver_payload.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `to (sau filter_recipients)`, `event`, `backend.send_messages`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`to (sau filter_recipients)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| to (sau filter_recipients) | P1: rỗng → no-op; P2: ≥1 địa chỉ | - | số địa chỉ: 0, 1 |
| event | P1: None; P2: Event | - | không có biên số – chỉ phân hoạch |
| backend.send_messages | P1: thành công | P2: ném SMTPException → propagate | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U354-BB-01 | to (sau filter_recipients): P2; event: P1; backend.send_messages: P1 | DEBUG=False; mock mailers.default | to=['a@pretalx.org','b@pretalx.org'], event=None, subject='S', body='B', html=None | build_message gọi với to=['a@pretalx.org','b@pretalx.org'], sender từ resolve_envelope(None,...); mailers.default.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | Pass |
| U354-BB-02 | to (sau filter_recipients): P2; event: P2; backend.send_messages: P1 | E smtp_use_custom=True (mock CustomSMTPBackend) | to=['a@pretalx.org'], cc=['c@x.org'], bcc=['b@x.org'], attachments=[...] | Gửi qua backend của event; build_message nhận đủ cc, bcc, attachments | Đúng như kết quả mong đợi | Pass |
| U354-BB-03 | to (sau filter_recipients): P1; event: P1 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | Pass |
| U354-BB-04 | to (sau filter_recipients): P2; event: P1; backend.send_messages: P2 | backend.send_messages ném SMTPException | to='a@pretalx.org' | SMTPException được ném ra cho caller | Đúng như kết quả mong đợi | Pass |
