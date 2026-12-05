# Bộ kiểm thử Hộp đen hợp nhất — V2-115 (`assert_rendered`)

- **File nguồn:** `src/pretalx/mail/domain/render.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_115_assert_rendered.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `subject`, `text`, `text_html`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `subject` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: FormattedString; P2: SafeString | P3: str thường; P4: None | không có biên số – chỉ phân hoạch |
| `text` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: FormattedString/SafeString | P2: str/None | không có biên số – chỉ phân hoạch |
| `text_html` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: None; P2: FormattedString/SafeString | P3: str thường | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `U189-BB-01` | Phân hoạch | subject: P1; text: P1; text_html: P1 | - | FormattedString('S'), FormattedString('T'), None | Không lỗi (None) | Đúng như kết quả mong đợi | **Pass** |
| `U189-BB-02` | Phân hoạch | subject: P2; text: P1; text_html: P2 | - | mark_safe('S'), FormattedString('T'), mark_safe('<p>T</p>') | Không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `U189-BB-03` | Phân hoạch | subject: P3; text: P1; text_html: P1 | - | 'S', FormattedString('T'), None | TypeError 'Mail subject must be a FormattedString or SafeString, got str.' | Đúng như kết quả mong đợi | **Pass** |
| `U189-BB-04` | Phân hoạch | subject: P4; text: P1; text_html: P1 | - | None, FormattedString('T'), None | TypeError 'Mail subject must be a FormattedString or SafeString, got NoneType.' | Đúng như kết quả mong đợi | **Pass** |
| `U189-BB-05` | Phân hoạch | subject: P1; text: P2; text_html: P1 | - | FormattedString('S'), 'T', None | TypeError 'Mail text must be a FormattedString or SafeString, got str.' | Đúng như kết quả mong đợi | **Pass** |
| `U189-BB-06` | Phân hoạch | subject: P1; text: P1; text_html: P3 | - | FormattedString('S'), FormattedString('T'), '<p>' | TypeError 'Mail text_html must be a FormattedString or SafeString or None, got str.' | Đúng như kết quả mong đợi | **Pass** |
