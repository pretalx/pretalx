# Bộ kiểm thử Hộp đen hợp nhất — V2-087 (`ComposeMailBaseView.get_form_kwargs`)

- **File nguồn:** `src/pretalx/orga/views/mails.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_087_ComposeMailBaseView_get_form_kwargs.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.form_class.base_fields & khóa khớp trong self.request.GET` — Kiểu/bước: `str / độ dài (ε = 1 ký tự)`, `nom`: `chuỗi hợp lệ giữa miền`, Biên & cận biên: len(base_fields): 0, 1, 2.
  - ``self.form_class.base_fields` & khóa khớp trong `self.request.GET`` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(base_fields)`: 0, 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `"template" trong self.request.GET & kết quả MailTemplate`, `get_send_mail_exceptions(self.request)`, ``"template"` trong `self.request.GET` & kết quả `MailTemplate``.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `"template" trong self.request.GET & kết quả MailTemplate` | domain / object (phân hoạch) | giá trị hợp lệ mặc định (xem Precondition) | P1: Không có "template"; P2: Có "template" và tìm thấy MailTemplate → nạp 4 trường vào initial; P3: Có "template" nhưng không tìm thấy (None) → không nạp | không có | không có biên số |
| `self.form_class.base_fields & khóa khớp trong self.request.GET` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: base_fields rỗng {}; P2: Có trường trong base_fields khớp GET → gán/ghi đè initial[key]; P3: Có trường trong base_fields nhưng không có trong GET → bỏ qua | không có | len(base_fields): 0, 1, 2 |
| `get_send_mail_exceptions(self.request)` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: Rỗng [] → may_skip_queue=True; P2: Có lỗi (vd ["err"]) → may_skip_queue=False | không có | Không có biên số – chỉ phân hoạch |
| ``self.form_class.base_fields` & khóa khớp trong `self.request.GET`` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | `len(base_fields)`: 0, 1, 2 |
| ``"template"` trong `self.request.GET` & kết quả `MailTemplate`` | int / miền có thứ tự | Norm (mặc định hợp lệ) | - | - | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-087-BB-01` | Phân hoạch | template: P1; base_fields: P3; errors: P1 | GET={}, base_fields={"subject": None}, errors=[] | view.get_form_kwargs() | kwargs["event"] is event, kwargs["initial"] == {}, kwargs["may_skip_queue"] is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-02` | Phân hoạch | template: P2 (tìm thấy); base_fields: P2 (ghi đè subject); errors: P2 | GET={"template": "5", "subject": "Override"}, template có subject="Orig", text="Body", reply_to="r@x.com", bcc="b@x.com", errors=["err"] | view.get_form_kwargs() | initial == {"subject": "Override", "text": "Body", "reply_to": "r@x.com", "bcc": "b@x.com"}, may_skip_queue is False | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-03` | Phân hoạch | template: P3 (không tìm thấy); base_fields: P3; errors: P1 | GET={"template": "999"}, ORM trả về None, base_fields={"subject": None}, errors=[] | view.get_form_kwargs() | initial == {}, may_skip_queue is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-04` | Phân hoạch | template: P1; base_fields: P1 (rỗng); errors: P1 | GET={"subject": "Ignored"}, base_fields={}, errors=[] | view.get_form_kwargs() | initial == {} (khóa ngoài base_fields không được nạp), may_skip_queue is True | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-05` | Biên | len(base_fields) = 0 (min, P1) | base_fields={}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-06` | Cận biên | len(base_fields) = 1 (min+1, P2) | base_fields={"subject": None}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {"subject": "Hi"} | Đúng như kết quả mong đợi | **Pass** |
| `V2-087-BB-07` | Cận biên | len(base_fields) = 2 (nhiều trường, 1 khớp 1 không) | base_fields={"subject": None, "text": None}, GET={"subject": "Hi"} | view.get_form_kwargs() | kwargs["initial"] == {"subject": "Hi"} | Đúng như kết quả mong đợi | **Pass** |
