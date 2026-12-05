# Kiểm thử Hộp đen hợp nhất — V2-087 (`ComposeMailBaseView.get_form_kwargs`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.form_class.base_fields & khóa khớp trong self.request.GET | Độ dài chuỗi (bước nhảy 1 ký tự) | chuỗi hợp lệ giữa miền | len(base_fields): 0, 1, 2 |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* "template" trong self.request.GET & kết quả MailTemplate, Get_send_mail_exceptions(self.request).

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| "template" trong self.request.GET & kết quả MailTemplate | P1: Không có "template"; P2: Có "template" và tìm thấy MailTemplate → nạp 4 trường vào initial; P3: Có "template" nhưng không tìm thấy (None) → không nạp | không có |
| Self.form_class.base_fields & khóa khớp trong self.request.GET | P1: base_fields rỗng {}; P2: Có trường trong base_fields khớp GET → gán/ghi đè initial[key]; P3: Có trường trong base_fields nhưng không có trong GET → bỏ qua | không có |
| Get_send_mail_exceptions(self.request) | P1: Rỗng [] → may_skip_queue=True; P2: Có lỗi (vd ["err"]) → may_skip_queue=False | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-087-BB-01` | Phân hoạch | template: P1; base_fields: P3; errors: P1 | GET={}, base_fields={"subject": None}, errors=[] | view.get_form_kwargs() | kwargs["event"] is event, kwargs["initial"] == {}, kwargs["may_skip_queue"] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-02` | Phân hoạch | template: P2 (tìm thấy); base_fields: P2 (ghi đè subject); errors: P2 | GET={"template": "5", "subject": "Override"}, template có subject="Orig", text="Body", reply_to="r@x.com", bcc="b@x.com", errors=["err"] | view.get_form_kwargs() | initial == {"subject": "Override", "text": "Body", "reply_to": "r@x.com", "bcc": "b@x.com"}, may_skip_queue is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-03` | Phân hoạch | template: P3 (không tìm thấy); base_fields: P3; errors: P1 | GET={"template": "999"}, ORM trả về None, base_fields={"subject": None}, errors=[] | view.get_form_kwargs() | initial == {}, may_skip_queue is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-04` | Phân hoạch | template: P1; base_fields: P1 (rỗng); errors: P1 | GET={"subject": "Ignored"}, base_fields={}, errors=[] | view.get_form_kwargs() | initial == {} (khóa ngoài base_fields không được nạp), may_skip_queue is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-05` | Biên | len(base_fields) = 0 (min, P1) | base_fields={}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-06` | Cận biên | len(base_fields) = 1 (min+1, P2) | base_fields={"subject": None}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {"subject": "Hi"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-07` | Cận biên | len(base_fields) = 2 (nhiều trường, 1 khớp 1 không) | base_fields={"subject": None, "text": None}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {"subject": "Hi"} | Đúng như kết quả mong đợi | **Pass** |
