# Bộ kiểm thử Hộp đen hợp nhất — V2-321 (`TestMailView.post`)

- **File nguồn:** `src/pretalx/orga/views/admin.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_321_TestMailView_post.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `len(settings.ADMINS)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: 0 (min-1), 1 (min), 2 (min+1).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kết quả task_send_transient`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `len(settings.ADMINS)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P2: >=1 -> gửi mail | P1: 0 (rỗng) -> báo lỗi | 0 (min-1), 1 (min), 2 (min+1) |
| `kết quả task_send_transient` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: thành công | P2: OSError; P3: smtplib.SMTPException; P4: exception khác | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U287-BB-01` | Phân hoạch | len(settings.ADMINS): P2; kết quả task_send_transient: P1 | ADMINS=['a@x.org','b@x.org','c@x.org']; task mock thành công; user admin | POST /orga/admin/ test mail | task_send_transient.apply gọi với to=['a@x.org','b@x.org','c@x.org'], subject 'pretalx test email', html=None; messages.success 'Test email sent successfully to: a@x.org, b@x.org, c@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-02` | Phân hoạch | len(settings.ADMINS): P1 | settings.ADMINS=[]; user admin | POST /orga/admin/ test mail | messages.error 'No administrator email addresses are configured. ...'; redirect 302 tới orga:admin.dashboard; không gọi task_send_transient.apply | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-03` | Phân hoạch | kết quả task_send_transient: P2 | ADMINS=['a@x.org']; apply ném ConnectionRefusedError('refused') | POST | messages.error 'Failed to send test email: refused'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-04` | Phân hoạch | kết quả task_send_transient: P3 | ADMINS=['a@x.org']; apply ném SMTPException('auth failed') | POST | messages.error 'Failed to send test email: auth failed'; redirect admin.dashboard; không có success | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-05` | Phân hoạch | kết quả task_send_transient: P4 | ADMINS=['a@x.org']; apply ném ValueError('x') | POST | Exception lan ra ngoài (HTTP 500), không bắt | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-06` | Biên | ADMINS: 1 | ADMINS=['a@x.org']; task mock thành công | POST | task_send_transient.apply gọi với to=['a@x.org']; messages.success 'Test email sent successfully to: a@x.org'; redirect admin.dashboard | Đúng như kết quả mong đợi | **Pass** |
| `U287-BB-07` | Cận biên | ADMINS: 2 | ADMINS=['a@x.org','b@x.org']; task thành công | POST | messages.success '... to: a@x.org, b@x.org' | Đúng như kết quả mong đợi | **Pass** |
