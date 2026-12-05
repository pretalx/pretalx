# Bộ kiểm thử Hộp đen hợp nhất — V2-082 (`MailTemplateForm.grouped_placeholders`)

- **File nguồn:** `src/pretalx/mail/interfaces/forms/template.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_082_MailTemplateForm_grouped_placeholders.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `placeholders (từ self.get_valid_placeholders(ignore_data=True))` — Kiểu/bước: `collection / int (ε = 1 phần tử)`, `nom`: `kích thước giữa miền hợp lệ`, Biên & cận biên: Số lượng placeholder: 0 ({}), 1, 2.
  - `placeholder.required_context` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: `len(required_context)`: 0 (`[]`), 1.
  - ``placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`)` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: Số lượng placeholder: 0 (`{}`), 1, 2.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `placeholder.is_visible`, `placeholder.render_sample(self.event)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `placeholders (từ self.get_valid_placeholders(ignore_data=True))` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Rỗng {} → defaultdict(list) rỗng; P2: Không rỗng | không có | Số lượng placeholder: 0 ({}), 1, 2 |
| `placeholder.is_visible` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: False → bỏ qua; P2: True → render sample + escape HTML + phân nhóm | không có | Không có biên số – chỉ phân hoạch |
| `placeholder.required_context` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: Khớp 1 khóa trong specificity ("slot", "submission", "user", "event", "other"); P2: Khớp nhiều khóa (vd ["event", "slot"]) → ưu tiên khóa đứng trước ("slot"); P3: Không khớp khóa nào (vd [], ["custom"]) → vào nhóm "other" | không có | `len(required_context)`: 0 (`[]`), 1 |
| `placeholder.render_sample(self.event)` | datetime (YYYY-MM-DD HH:MM:SS) | Norm (mặc định hợp lệ) | P1: Chuỗi thường; P2: Chuỗi chứa HTML (<b>x</b>) → escape thành &lt;b&gt;x&lt;/b&gt; | không có | Không có biên số – chỉ phân hoạch |
| ``placeholders` (từ `self.get_valid_placeholders(ignore_data=True)`)` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | Số lượng placeholder: 0 (`{}`), 1, 2 |

## 3. Bảng Test Case Hộp đen hợp nhất (10 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-082-BB-01` | Phân hoạch | placeholders: P1 (rỗng) | get_valid_placeholders trả về {} | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-02` | Phân hoạch | is_visible: P1 (False) | 1 placeholder với is_visible=False | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {}, không gọi render_sample | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-03` | Phân hoạch | is_visible: P2; required_context: P1 (["event"]); render_sample: P2 (HTML) | 1 placeholder hiển thị, required_context=["event"], render_sample trả về "<b>Conf</b>" | MailTemplateForm.grouped_placeholders.func(form) | result["event"] == [ph], ph.rendered_sample == "&lt;b&gt;Conf&lt;/b&gt;" | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-04` | Phân hoạch | is_visible: P2; required_context: P2 (nhiều khóa ["event", "slot"]) | 1 placeholder hiển thị với required_context=["event", "slot"] | MailTemplateForm.grouped_placeholders.func(form) | Vào duy nhất nhóm "slot" ("event" không chứa ph) | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-05` | Phân hoạch | is_visible: P2; required_context: P3 (["unknown"]) | 1 placeholder hiển thị với required_context=["unknown"] | MailTemplateForm.grouped_placeholders.func(form) | Vào nhóm "other" (result["other"] == [ph]) | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-06` | Biên | len(placeholders) = 0 (min, P1) | get_valid_placeholders trả về {} | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-07` | Cận biên | len(placeholders) = 1 (min+1, P2) | 1 placeholder hiển thị (required_context=["user"]) | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"user": [p1]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-08` | Cận biên | len(placeholders) = 2 (nhiều phần tử cùng nhóm) | 2 placeholder hiển thị cùng required_context=["submission"] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"submission": [p1, p2]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-09` | Biên | len(required_context) = 0 ([], rơi vào other) | 1 placeholder hiển thị với required_context=[] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"other": [p1]} | Đúng như kết quả mong đợi | **Pass** |
| `V2-082-BB-10` | Cận biên | len(required_context) = 1 (["slot"]) | 1 placeholder hiển thị với required_context=["slot"] | MailTemplateForm.grouped_placeholders.func(form) | dict(result) == {"slot": [p1]} | Đúng như kết quả mong đợi | **Pass** |
