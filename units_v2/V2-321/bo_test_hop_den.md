# Kiểm thử Hộp đen hợp nhất — V2-321 (`TestMailView.post`)

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_321_TestMailView_post.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Len(settings.ADMINS) | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | 0 (min-1), 1 (min), 2 (min+1) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Kết quả task_send_transient.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Len(settings.ADMINS) | P2: >=1 -> gửi mail | P1: 0 (rỗng) -> báo lỗi |
| Kết quả task_send_transient | P1: thành công | P2: OSError; P3: smtplib.SMTPException; P4: exception khác |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U287-BB-01` | Phân hoạch | len(settings.ADMINS): P2; kết quả task_send_transient: P1 | ADMINS=['a@x.org','b@x.org','c@x.org']; task mock thành công; user admin | POST /orga/admin/ test mail | task_send_transient.apply gọi với to=['a@x.org','b@x.org','c@x.org'], subject 'pretalx test email', html=None; messages.success 'Test email sent successfully to: a@x.org, b@x.org, c@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-02` | Phân hoạch | len(settings.ADMINS): P1 | settings.ADMINS=[]; user admin | POST /orga/admin/ test mail | messages.error 'No administrator email addresses are configured. ...'; redirect 302 tới orga:admin.dashboard; không gọi task_send_transient.apply | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-03` | Phân hoạch | kết quả task_send_transient: P2 | ADMINS=['a@x.org']; apply ném ConnectionRefusedError('refused') | POST | messages.error 'Failed to send test email: refused'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-04` | Phân hoạch | kết quả task_send_transient: P3 | ADMINS=['a@x.org']; apply ném SMTPException('auth failed') | POST | messages.error 'Failed to send test email: auth failed'; redirect admin.dashboard; không có success | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-05` | Phân hoạch | kết quả task_send_transient: P4 | ADMINS=['a@x.org']; apply ném ValueError('x') | POST | Exception lan ra ngoài (HTTP 500), không bắt | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-06` | Biên | ADMINS: 1 | ADMINS=['a@x.org']; task mock thành công | POST | task_send_transient.apply gọi với to=['a@x.org']; messages.success 'Test email sent successfully to: a@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-07` | Cận biên | ADMINS: 2 | ADMINS=['a@x.org','b@x.org']; task thành công | POST | messages.success '... to: a@x.org, b@x.org' | Đúng như kết quả mong đợi | **Pass** |
