# U249 · `MailDetail.form_valid` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/orga/views/mails.py` (dòng 329–348)
- Test File: `kiemthu_tests/Unit/bo_test_phan_hoach/test_U249_MailDetail_form_valid.py`

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| form.data['form'] (action) | P1: 'send'; P2: 'save' hoặc thiếu; P3: giá trị lạ -> như save | - | không có biên số – chỉ phân hoạch |
| get_send_mail_exceptions(request) | P1: rỗng; P2: >=1 lỗi | - | số lỗi: 0, 1, 2 |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| U249-BB-01 | form.data['form'] (action): P1; get_send_mail_exceptions(request): P1 | mail nháp M của event; SMTP cấu hình đúng | POST form='send' | M được lưu; send_draft(M) được gọi; messages.success 'The email has been sent.'; trả về result của super | Đúng như kết quả mong đợi | Pass |
| U249-BB-02 | get_send_mail_exceptions(request): P2 | get_send_mail_exceptions trả ['e1','e2','e3'] | POST form='send' | M đã lưu nhưng không gửi; 3 messages.error 'e1','e2','e3'; send_draft không gọi; redirect get_success_url() | Đúng như kết quả mong đợi | Pass |
| U249-BB-03 | form.data['form'] (action): P2 | mail nháp M của event | POST form='save', subject mới | M lưu với subject mới, event=request.event; messages.success 'The email has been saved. When you send it, the updated text will be used.'; send_draft không gọi; trả về result của super | Đúng như kết quả mong đợi | Pass |
| U249-BB-04 | form.data['form'] (action): P3 | mail nháp M | POST form='foo' | Xử lý như save: messages.success 'The email has been saved...', không gửi | Đúng như kết quả mong đợi | Pass |
