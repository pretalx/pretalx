# U078 · `resolve_envelope` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/mail/domain/smtp.py` (dòng 102–127)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U078_resolve_envelope.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `reply_to (tham số)`, `event`, `mail_settings['smtp_use_custom'] / mail_from`, `mail_settings['reply_to']`, `event.email`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`reply_to (tham số)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| reply_to (tham số) | P1: None/''/[] ; P2: str có dấu phẩy; P3: list | - | số địa chỉ: 0, 1, 2 |
| event | P1: None (mail hệ thống); P2: Event | - | không có biên số – chỉ phân hoạch |
| mail_settings['smtp_use_custom'] / mail_from | P1: False → sender=MAIL_FROM; P2: True + mail_from có giá trị; P3: True + mail_from rỗng | - | không có biên số – chỉ phân hoạch |
| mail_settings['reply_to'] | P1: rỗng; P2: có giá trị | - | không có biên số – chỉ phân hoạch |
| event.email | P1: có giá trị; P2: rỗng | - | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U078-BB-01 | reply_to (tham số): P2; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, 'a@x.org,b@y.org') | ('pretalx <noreply@pretalx.org>', ['a@x.org','b@y.org'], mailers.default) | Đúng như kết quả mong đợi | Pass |
| U078-BB-02 | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P1; mail_settings['reply_to']: P1; event.email: P1 | E.name='Conf', E.email='orga@conf.org', smtp_use_custom=False, reply_to='' | resolve_envelope(E, None) | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <orga@conf.org>']; backend mailers.default | Đúng như kết quả mong đợi | Pass |
| U078-BB-03 | reply_to (tham số): P3; event: P2; mail_settings['smtp_use_custom'] / mail_from: P2; mail_settings['reply_to']: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='Team <team@conf.org>', mail_settings reply_to='help@conf.org' | resolve_envelope(E, ['x@y.org']) | sender=='Conf <team@conf.org>'; reply_to==['x@y.org'] (ưu tiên tham số, không định dạng lại); backend là CustomSMTPBackend | Đúng như kết quả mong đợi | Pass |
| U078-BB-04 | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P3; mail_settings['reply_to']: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='', mail_settings reply_to='help@conf.org'; settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(E, '') | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <help@conf.org>']; backend là CustomSMTPBackend | Đúng như kết quả mong đợi | Pass |
| U078-BB-05 | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P1; mail_settings['reply_to']: P1; event.email: P2 | smtp_use_custom=False, mail_settings reply_to='', E.email='' | resolve_envelope(E, None) | Mong đợi reply_to==[]; thực tế ['Conf <>'] [NGHI LỖI: như trên] | XFAIL (NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>') | XFAIL |
| U078-BB-06 | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P2; mail_settings['reply_to']: P1 | smtp_use_custom=True, mail_from='team@conf.org', mail_settings reply_to='' | resolve_envelope(E, None) | Mong đợi reply_to==[] (không có Reply-To); thực tế reply_to=='' được bọc thành ['Conf <>'] [NGHI LỖI: tạo Reply-To rỗng không hợp lệ] | XFAIL (NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']) | XFAIL |
