# Kiểm thử Hộp đen hợp nhất — V2-081 (`resolve_envelope`)

- **File nguồn:** `src/pretalx/mail/domain/smtp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_081_resolve_envelope.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Reply_to (tham số) | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | số địa chỉ: 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Event, Mail_settings['smtp_use_custom'] / mail_from, Mail_settings['reply_to'], Event.email.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Reply_to (tham số) | P1: None/''/[] ; P2: str có dấu phẩy; P3: list | — |
| Event | P1: None (mail hệ thống); P2: Event | — |
| Mail_settings['smtp_use_custom'] / mail_from | P1: False → sender=MAIL_FROM; P2: True + mail_from có giá trị; P3: True + mail_from rỗng | — |
| Mail_settings['reply_to'] | P1: rỗng; P2: có giá trị | — |
| Event.email | P1: có giá trị; P2: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U078-BB-01` | Phân hoạch | reply_to (tham số): P2; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, 'a@x.org,b@y.org') | ('pretalx <noreply@pretalx.org>', ['a@x.org','b@y.org'], mailers.default) | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-02` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P1; mail_settings['reply_to']: P1; event.email: P1 | E.name='Conf', E.email='orga@conf.org', smtp_use_custom=False, reply_to='' | resolve_envelope(E, None) | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <orga@conf.org>']; backend mailers.default | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-03` | Phân hoạch | reply_to (tham số): P3; event: P2; mail_settings['smtp_use_custom'] / mail_from: P2; mail_settings['reply_to']: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='Team <team@conf.org>', mail_settings reply_to='help@conf.org' | resolve_envelope(E, ['x@y.org']) | sender=='Conf <team@conf.org>'; reply_to==['x@y.org'] (ưu tiên tham số, không định dạng lại); backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-04` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P3; mail_settings['reply_to']: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='', mail_settings reply_to='help@conf.org'; settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(E, '') | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <help@conf.org>']; backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-05` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P1; mail_settings['reply_to']: P1; event.email: P2 | smtp_use_custom=False, mail_settings reply_to='', E.email='' | resolve_envelope(E, None) | Mong đợi reply_to==[]; thực tế ['Conf <>'] [NGHI LỖI: như trên] | XFAIL (NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>') | **XFAIL** |
| `U078-BB-06` | Phân hoạch | reply_to (tham số): P1; event: P2; mail_settings['smtp_use_custom'] / mail_from: P2; mail_settings['reply_to']: P1 | smtp_use_custom=True, mail_from='team@conf.org', mail_settings reply_to='' | resolve_envelope(E, None) | Mong đợi reply_to==[] (không có Reply-To); thực tế reply_to=='' được bọc thành ['Conf <>'] [NGHI LỖI: tạo Reply-To rỗng không hợp lệ] | XFAIL (NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']) | **XFAIL** |
| `U078-BB-07` | Biên | reply_to 0 địa chỉ; event P1 | - | resolve_envelope(None, None) | reply_to == [] | Đúng như kết quả mong đợi | **Pass** |
| `U078-BB-08` | Cận biên | reply_to str 2 địa chỉ có phần rỗng | - | resolve_envelope(E, 'a@x.org,,b@y.org') | reply_to==['a@x.org','b@y.org'] | Đúng như kết quả mong đợi | **Pass** |
