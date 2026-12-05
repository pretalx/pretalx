# Kiểm thử Hộp đen hợp nhất — V2-307 (`MailTemplate.clean`)

- **File nguồn:** `src/pretalx/mail/models/templates.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_307_MailTemplate_clean.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Chỉ các biến **đếm được / có thứ tự số** mới lấy được biên và 2 cận biên (`biên - ε`, `biên`, `biên + ε`). Khi thử từng mốc biên của 1 biến, tất cả các biến còn lại giữ nguyên ở mức bình thường (`nom`).

| Biến đầu vào | Kiểu & bước nhảy (`ε`) | Giá trị bình thường (`nom`) | Biên & cận biên xét kiểm thử |
|---|---|---|---|
| Self.text | Độ dài chuỗi (bước nhảy 1 ký tự) | mức bình thường giữa vùng hợp lệ | độ dài `len(self.text)`: 0 (`""`, biên bỏ qua), 1 (`"a"`, cận biên kiểm tra) |

*Các biến còn lại chỉ là Bật/Tắt hoặc trạng thái rời rạc (không có biên số), nên giữ cố định ở mức bình thường khi thử biên:* Self.event_id.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.text | P1: rỗng ("", None) → bỏ qua kiểm tra liên kết; P2: khác rỗng, không có liên kết rỗng → hợp lệ | P3: khác rỗng, chứa liên kết có href rỗng → ValidationError({"text": ...}) |
| Self.event_id | P1: None / 0 (falsy) → bỏ qua kiểm tra liên kết; P2: ID hợp lệ (truthy) → thực hiện kiểm tra khi self.text khác rỗng | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-307-BB-01` | Phân hoạch | self.text: P1 (""); self.event_id: P2 (1) | tmpl.text="", tmpl.event_id=1; stub super().clean và validate_text_no_empty_links | tmpl.clean() | Trả về None, không gọi validate_text_no_empty_links | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-02` | Phân hoạch | self.text: P2 ("Hello"); self.event_id: P1 (None) | tmpl.text="Hello", tmpl.event_id=None | tmpl.clean() | Trả về None, không gọi validate_text_no_empty_links | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-03` | Phân hoạch | self.text: P2; self.event_id: P2 | tmpl.text="Hello [site](https://example.com)", tmpl.event_id=1, validate_text_no_empty_links không lỗi | tmpl.clean() | Gọi validate_text_no_empty_links và trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-04` | Phân hoạch | self.text: P3; self.event_id: P2 | tmpl.text="Broken [link]()", tmpl.event_id=1, validate_text_no_empty_links ném ValidationError("Empty link") | tmpl.clean() | Ném ValidationError với error_dict có khóa "text" chứa ["Empty link"] | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-05` | Biên | len(self.text) = 0 ("", P1) | tmpl.text="", tmpl.event_id=1 | tmpl.clean() | Bỏ qua validate_text_no_empty_links, trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-307-BB-06` | Cận biên | len(self.text) = 1 ("a", 0 + 1, P2) | tmpl.text="a", tmpl.event_id=1 | tmpl.clean() | Gọi validate_text_no_empty_links đúng 1 lần, trả về None | Đúng như kết quả mong đợi | **Pass** |
