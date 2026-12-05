# Bộ kiểm thử Hộp đen hợp nhất — V2-081 (`resolve_envelope`)

- **File nguồn:** `src/pretalx/mail/domain/smtp.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_081_resolve_envelope.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `reply_to (tham số)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: số địa chỉ: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `event`, `mail_settings['smtp_use_custom'] / mail_from`, `mail_settings['reply_to']`, `event.email`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `reply_to (tham số)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: None/''/[] ; P2: str có dấu phẩy; P3: list | - | số địa chỉ: 0, 1, 2 |
| `event` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None (mail hệ thống); P2: Event | - | Không có biên số – chỉ phân hoạch |
| `mail_settings['smtp_use_custom'] / mail_from` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: False → sender=MAIL_FROM; P2: True + mail_from có giá trị; P3: True + mail_from rỗng | - | Không có biên số – chỉ phân hoạch |
| `mail_settings['reply_to']` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: rỗng; P2: có giá trị | - | Không có biên số – chỉ phân hoạch |
| `event.email` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: có giá trị; P2: rỗng | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U078-BB-01` | Phân hoạch | reply_to (tham số): P2; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, 'a@x.org,b@y.org') | ('pretalx <noreply@pretalx.org>', ['a@x.org','b@y.org'], mailers.default) | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-02` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P1; mail_settings['reply_to']: P1; event.email: P1 | E.name='Conf', E.email='orga@conf.org', smtp_use_custom=False, reply_to='' | resolve_envelope(E, None) | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <orga@conf.org>']; backend mailers.default | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-03` | Phân hoạch | reply_to (tham số): P3; event: P2; mail_settings['smtp_use_custom'] / mail_from: P2; mail_settings['reply_to']: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='Team <team@conf.org>', mail_settings reply_to='help@conf.org' | resolve_envelope(E, ['x@y.org']) | sender=='Conf <team@conf.org>'; reply_to==['x@y.org'] (ưu tiên tham số, không định dạng lại); backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-04` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P3; mail_settings['reply_to']: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='', mail_settings reply_to='help@conf.org'; settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(E, '') | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <help@conf.org>']; backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-05` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P1; mail_settings['reply_to']: P1; event.email: P2 | smtp_use_custom=False, mail_settings reply_to='', E.email='' | resolve_envelope(E, None) | Mong đợi reply_to==[]; thực tế ['Conf <>'] [NGHI LỖI: như trên] | XFAIL (NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>') | **XFAIL** |
| `U078-BB-06` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P2; mail_settings['reply_to']: P1 | smtp_use_custom=True, mail_from='team@conf.org', mail_settings reply_to='' | resolve_envelope(E, None) | Mong đợi reply_to==[] (không có Reply-To); thực tế reply_to=='' được bọc thành ['Conf <>'] [NGHI LỖI: tạo Reply-To rỗng không hợp lệ] | XFAIL (NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']) | **XFAIL** |
| `U078-BB-07` | Biên | reply_to 0 địa chỉ; event P1 | - | resolve_envelope(None, None) | reply_to == [] | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-08` | Cận biên | reply_to str 2 địa chỉ có phần rỗng | - | resolve_envelope(E, 'a@x.org,,b@y.org') | reply_to==['a@x.org','b@y.org'] | Đúng như kết quả mong đợi | **Pass** |
