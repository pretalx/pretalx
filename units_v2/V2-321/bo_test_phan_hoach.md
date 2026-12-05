# U287 · `TestMailView.post` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/admin.py` (dòng 69–106)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U287_TestMailView_post.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): `len(settings.ADMINS)`, `kết quả task_send_transient`.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (`len(settings.ADMINS)`) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| len(settings.ADMINS) | P2: >=1 -> gửi mail | P1: 0 (rỗng) -> báo lỗi | 0 (min-1), 1 (min), 2 (min+1) |
| kết quả task_send_transient | P1: thành công | P2: OSError; P3: smtplib.SMTPException; P4: exception khác | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U287-BB-01 | len(settings.ADMINS): P2; kết quả task_send_transient: P1 | ADMINS=['a@x.org','b@x.org','c@x.org']; task mock thành công; user admin | POST /orga/admin/ test mail | task_send_transient.apply gọi với to=['a@x.org','b@x.org','c@x.org'], subject 'pretalx test email', html=None; messages.success 'Test email sent successfully to: a@x.org, b@x.org, c@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | Pass |
| U287-BB-02 | len(settings.ADMINS): P1 | settings.ADMINS=[]; user admin | POST /orga/admin/ test mail | messages.error 'No administrator email addresses are configured. ...'; redirect 302 tới orga:admin.dashboard; không gọi task_send_transient.apply | Đúng như kết quả mong đợi | Pass |
| U287-BB-03 | kết quả task_send_transient: P2 | ADMINS=['a@x.org']; apply ném ConnectionRefusedError('refused') | POST | messages.error 'Failed to send test email: refused'; redirect admin.dashboard | Đúng như kết quả mong đợi | Pass |
| U287-BB-04 | kết quả task_send_transient: P3 | ADMINS=['a@x.org']; apply ném SMTPException('auth failed') | POST | messages.error 'Failed to send test email: auth failed'; redirect admin.dashboard; không có success | Đúng như kết quả mong đợi | Pass |
| U287-BB-05 | kết quả task_send_transient: P4 | ADMINS=['a@x.org']; apply ném ValueError('x') | POST | Exception lan ra ngoài (HTTP 500), không bắt | Đúng như kết quả mong đợi | Pass |
