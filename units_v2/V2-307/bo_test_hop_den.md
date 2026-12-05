# Bộ kiểm thử Hộp đen hợp nhất — V2-307 (`MailTemplate.clean`)

- **File nguồn:** `src/pretalx/mail/models/templates.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_307_MailTemplate_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `self.text` — Kiểu/bước: `str / độ dài (int) (ε = 1 ký tự)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `len(self.text)`: 0 (`""`, biên bỏ qua), 1 (`"a"`, cận biên kiểm tra).
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.event_id`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.text` | str / độ dài (int) (ε = 1 ký tự) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | P1: rỗng ("", None) → bỏ qua kiểm tra liên kết; P2: khác rỗng, không có liên kết rỗng → hợp lệ | P3: khác rỗng, chứa liên kết có href rỗng → ValidationError({"text": ...}) | độ dài `len(self.text)`: 0 (`""`, biên bỏ qua), 1 (`"a"`, cận biên kiểm tra) |
| `self.event_id` | int / số lượng phần tử | Norm (mặc định hợp lệ) | P1: None / 0 (falsy) → bỏ qua kiểm tra liên kết; P2: ID hợp lệ (truthy) → thực hiện kiểm tra khi self.text khác rỗng | không có | Không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-307-BB-01` | Phân hoạch | self.text: P1 (""); self.event_id: P2 (1) | tmpl.text="", tmpl.event_id=1; stub super().clean và validate_text_no_empty_links | tmpl.clean() | Trả về None, không gọi validate_text_no_empty_links | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-02` | Phân hoạch | self.text: P2 ("Hello"); self.event_id: P1 (None) | tmpl.text="Hello", tmpl.event_id=None | tmpl.clean() | Trả về None, không gọi validate_text_no_empty_links | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-03` | Phân hoạch | self.text: P2; self.event_id: P2 | tmpl.text="Hello [site](https://example.com)", tmpl.event_id=1, validate_text_no_empty_links không lỗi | tmpl.clean() | Gọi validate_text_no_empty_links và trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-04` | Phân hoạch | self.text: P3; self.event_id: P2 | tmpl.text="Broken [link]()", tmpl.event_id=1, validate_text_no_empty_links ném ValidationError("Empty link") | tmpl.clean() | Ném ValidationError với error_dict có khóa "text" chứa ["Empty link"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-05` | Biên | len(self.text) = 0 ("", P1) | tmpl.text="", tmpl.event_id=1 | tmpl.clean() | Bỏ qua validate_text_no_empty_links, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-06` | Cận biên | len(self.text) = 1 ("a", 0 + 1, P2) | tmpl.text="a", tmpl.event_id=1 | tmpl.clean() | Gọi validate_text_no_empty_links đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
