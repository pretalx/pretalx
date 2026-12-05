# Bộ kiểm thử Hộp đen hợp nhất — V2-302 (`deliver_payload`)

- **File nguồn:** `src/pretalx/mail/domain/smtp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_302_deliver_payload.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `to (sau filter_recipients)` — Kiểu/bước: `int / số lượng phần tử (ε = 1)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số địa chỉ: 0, 1.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `backend.send_messages`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `to (sau filter_recipients)` | int / số lượng phần tử (ε = 1) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng → no-op; P2: ≥1 địa chỉ | - | số địa chỉ: 0, 1 |
| `event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None; P2: Event | - | Không có biên số – chỉ phân hoạch |
| `backend.send_messages` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: thành công | P2: ném SMTPException → propagate | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U354-BB-01` | Phân hoạch | to (sau filter_recipients): P2; event: P1; backend.send_messages: P1 | DEBUG=False; mock mailers.default | to=['a@pretalx.org','b@pretalx.org'], event=None, subject='S', body='B', html=None | build_message gọi với to=['a@pretalx.org','b@pretalx.org'], sender từ resolve_envelope(None,...); mailers.default.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
| `U354-BB-02` | Phân hoạch | to (sau filter_recipients): P2; event: P2; backend.send_messages: P1 | E smtp_use_custom=True (mock CustomSMTPBackend) | to=['a@pretalx.org'], cc=['c@x.org'], bcc=['b@x.org'], attachments=[...] | Gửi qua backend của event; build_message nhận đủ cc, bcc, attachments | Đúng như kết quả mong đợi | **Pass** |
| `U354-BB-03` | Phân hoạch | to (sau filter_recipients): P1; event: P1 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U354-BB-04` | Phân hoạch | to (sau filter_recipients): P2; event: P1; backend.send_messages: P2 | backend.send_messages ném SMTPException | to='a@pretalx.org' | SMTPException được ném ra cho caller | Đúng như kết quả mong đợi | **Pass** |
| `U354-BB-05` | Biên | to: 0 | DEBUG=False, backend smtp | to='x@example.com', event=None, subject='S', body='B', html=None | Return None; resolve_envelope/build_message/send_messages không được gọi | Đúng như kết quả mong đợi | **Pass** |
| `U354-BB-06` | Cận biên | to: 1 địa chỉ (ngay trên biên 0); event P1 | mock backend | to='a@pretalx.org', event=None | build_message gọi với to=['a@pretalx.org'], sender từ resolve_envelope(None,...); backend.send_messages([email]) gọi 1 lần | Đúng như kết quả mong đợi | **Pass** |
