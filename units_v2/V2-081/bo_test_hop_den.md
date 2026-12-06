# Kiểm thử Hộp đen hợp nhất — V2-081 (`resolve_envelope`)

- **File nguồn:** `src/pretalx/mail/domain/smtp.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_081_resolve_envelope.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Số địa chỉ phản hồi truyền vào (`reply_to`) | Số lượng phần tử (bước nhảy 1) | 3 địa chỉ | 0 (không thể < 0), 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Đối tượng sự kiện (`event`), Cờ dùng SMTP riêng (`smtp_use_custom`), Địa chỉ gửi tùy chỉnh (`mail_settings['mail_from']`), Địa chỉ phản hồi cấu hình sự kiện (`mail_settings['reply_to']`), Email của sự kiện (`event.email`).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Danh sách địa chỉ phản hồi truyền vào (`reply_to`) | P1: rỗng (`None` hoặc chuỗi rỗng hoặc `[]`); P2: chuỗi phân tách dấu phẩy; P3: danh sách chuỗi | — |
| Đối tượng sự kiện (`event`) | P1: `None` (thư hệ thống); P2: đối tượng `Event` | — |
| Cờ dùng SMTP riêng (`smtp_use_custom`) | P1: `False` → dùng `MAIL_FROM`; P2: `True` | — |
| Địa chỉ gửi tùy chỉnh (`mail_settings['mail_from']`) | P1: rỗng; P2: có giá trị | — |
| Địa chỉ phản hồi cấu hình sự kiện (`mail_settings['reply_to']`) | P1: rỗng; P2: có giá trị | — |
| Email của sự kiện (`event.email`) | P1: có giá trị; P2: rỗng | — |

## 3. Bảng Test Case Hộp đen hợp nhất (9 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-081-BB-01` | Phân hoạch | reply_to: P2; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, 'a@x.org,b@y.org') | ('pretalx <noreply@pretalx.org>', ['a@x.org','b@y.org'], mailers.default) | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-02` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P1; mail_from: P1; settings reply_to: P1; event.email: P1 | E.name='Conf', E.email='orga@conf.org', smtp_use_custom=False, reply_to='' | resolve_envelope(E, None) | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <orga@conf.org>']; backend mailers.default | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-03` | Phân hoạch | reply_to: P3; event: P2; smtp_use_custom: P2; mail_from: P2; settings reply_to: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='Team <team@conf.org>', mail_settings reply_to='help@conf.org' | resolve_envelope(E, ['x@y.org']) | sender=='Conf <team@conf.org>'; reply_to==['x@y.org'] (ưu tiên tham số, không định dạng lại); backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-04` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P2; mail_from: P1; settings reply_to: P2; event.email: P1 | E.name='Conf', E.email='orga@conf.org'; smtp_use_custom=True, mail_from='', mail_settings reply_to='help@conf.org'; settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(E, '') | sender=='Conf <noreply@pretalx.org>'; reply_to==['Conf <help@conf.org>']; backend là CustomSMTPBackend | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-05` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P1; mail_from: P1; settings reply_to: P1; event.email: P2 | smtp_use_custom=False, mail_settings reply_to='', E.email='' | resolve_envelope(E, None) | Mong đợi reply_to==[]; thực tế ['Conf <>'] [NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>'] | Fail (NGHI LỖI: event.email rỗng tạo Reply-To 'Conf <>') | **Fail** |
| `V2-081-BB-06` | Phân hoạch | reply_to: P1; event: P2; smtp_use_custom: P2; mail_from: P2; settings reply_to: P1 | smtp_use_custom=True, mail_from='team@conf.org', mail_settings reply_to='' | resolve_envelope(E, None) | Mong đợi reply_to==[] (không có Reply-To); thực tế reply_to=='' được bọc thành ['Conf <>'] [NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']] | Fail (NGHI LỖI: reply_to rỗng được bọc thành ['Conf <>']) | **Fail** |
| `V2-081-BB-07` | Biên | số địa chỉ reply_to = 0; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, None) | reply_to == [] | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-08` | Cận biên | số địa chỉ reply_to = 2 (chuỗi có phần rỗng); event: P2 | E.name='Conf', E.email='orga@conf.org' | resolve_envelope(E, 'a@x.org,,b@y.org') | reply_to==['a@x.org','b@y.org'] | Đúng như kết quả mong đợi | **Pass** |
| `V2-081-BB-09` | Cận biên | số địa chỉ reply_to = 1; event: P1 | settings.MAIL_FROM='noreply@pretalx.org' | resolve_envelope(None, ['a@x.org']) | reply_to == ['a@x.org'] | Đúng như kết quả mong đợi | **Pass** |
