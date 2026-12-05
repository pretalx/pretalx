# Bộ kiểm thử Hộp đen hợp nhất — V2-391 (`Submission.get_content_locale_display`)

- **File nguồn:** `src/pretalx/submission/models/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_391_Submission_get_content_locale_display.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.content_locale`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.content_locale` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: thuộc event.named_content_locales; P2: không thuộc named_content_locales nhưng thuộc event.available_content_locales; P3: không thuộc cả hai danh sách | - | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-391-BB-01` | Phân hoạch | content_locale: P1 | named_content_locales=[("en", "English")], available_content_locales=[("en", "English"), ("vi", "Vietnamese")] | content_locale="en" | "English" | Đúng như kết quả mong đợi | **Pass** |
| `V2-391-BB-02` | Phân hoạch | content_locale: P2 | named_content_locales=[("en", "English")], available_content_locales=[("en", "English"), ("vi", "Vietnamese")] | content_locale="vi" | "Vietnamese" | Đúng như kết quả mong đợi | **Pass** |
| `V2-391-BB-03` | Phân hoạch | content_locale: P3 | named_content_locales=[("en", "English")], available_content_locales=[("en", "English")] | content_locale="xx" | "xx" (fallback về chính mã ngôn ngữ) | Đúng như kết quả mong đợi | **Pass** |
