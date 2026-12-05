# Bộ kiểm thử Hộp đen hợp nhất — V2-186 (`SpeakerInviteForm.clean`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/profile.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_186_SpeakerInviteForm_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh (OFAT quanh `nom`):**
  - `data["subject"] (từ super().clean())` — Kiểu/bước: `date (ε = 1 ngày)`, `nom`: `mốc ngày giữa miền hợp lệ`, Biên & cận biên: độ dài subject: 0 ("", bỏ qua) vs 1 ("a", gọi kiểm tra).
  - `data["text"] (từ super().clean())` — Kiểu/bước: `date (ε = 1 ngày)`, `nom`: `mốc ngày giữa miền hợp lệ`, Biên & cận biên: độ dài text: 0 ("", bỏ qua) vs 1 ("a", gọi kiểm tra).
  - ``data["subject"]` (từ `super().clean()`)` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `subject`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra).
  - ``data["text"]` (từ `super().clean()`)` — Kiểu/bước: `date (YYYY-MM-DD) (ε = 1 ngày)`, `nom`: `Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input)`, Biên & cận biên: độ dài `text`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra).

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data["subject"] (từ super().clean())` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: chuỗi không rỗng hợp lệ → gọi validate_invitation_text(..., require_invitation_link=False); P2: rỗng "" / None / vắng mặt → bỏ qua | P3: chuỗi không hợp lệ → validate_invitation_text ném forms.ValidationError → gọi self.add_error("subject", exc) | độ dài subject: 0 ("", bỏ qua) vs 1 ("a", gọi kiểm tra) |
| `data["text"] (từ super().clean())` | date (ε = 1 ngày) | mốc ngày giữa miền hợp lệ | P1: chuỗi không rỗng hợp lệ → gọi validate_invitation_text(..., require_invitation_link=True); P2: rỗng "" / None / vắng mặt → bỏ qua | P3: chuỗi không hợp lệ → validate_invitation_text ném forms.ValidationError → gọi self.add_error("text", exc) | độ dài text: 0 ("", bỏ qua) vs 1 ("a", gọi kiểm tra) |
| ``data["subject"]` (từ `super().clean()`)` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `subject`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra) |
| ``data["text"]` (từ `super().clean()`)` | date (YYYY-MM-DD) (ε = 1 ngày) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | - | - | độ dài `text`: `0` (`""`, bỏ qua) vs `1` (`"a"`, gọi kiểm tra) |

## 3. Bảng Test Case Hộp đen hợp nhất (8 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-186-BB-01` | Phân hoạch | data["subject"]: P1; data["text"]: P1 | super().clean() trả về {"subject": "Hello {name}", "text": "Join {url}"}; validate_invitation_text không lỗi | SpeakerInviteForm.clean(form) | Gọi validate_invitation_text cho "subject" (require_invitation_link=False) và "text" (require_invitation_link=True), không gọi add_error, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-02` | Phân hoạch | data["subject"]: P2; data["text"]: P2 | super().clean() trả về {"subject": "", "text": None} | SpeakerInviteForm.clean(form) | Không gọi validate_invitation_text, không gọi add_error, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-03` | Phân hoạch | data["subject"]: P3; data["text"]: P1 | super().clean() trả về {"subject": "Bad {x}", "text": "Join {url}"}; validate_invitation_text ném ValidationError cho "subject" | SpeakerInviteForm.clean(form) | Gọi add_error("subject", exc) đúng 1 lần, vẫn kiểm tra "text", trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-04` | Phân hoạch | data["subject"]: P1; data["text"]: P3 | super().clean() trả về {"subject": "Hello", "text": "Missing link"}; validate_invitation_text ném ValidationError cho "text" | SpeakerInviteForm.clean(form) | Gọi add_error("text", exc) đúng 1 lần, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-05` | Phân hoạch | data["subject"]: P3; data["text"]: P3 | super().clean() trả về {"subject": "Bad1", "text": "Bad2"}; cả hai đều ném ValidationError | SpeakerInviteForm.clean(form) | Gọi add_error cho cả "subject" và "text", trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-06` | Biên | len(data["subject"]) == 0, len(data["text"]) == 0 (min) | super().clean() trả về {"subject": "", "text": ""} | SpeakerInviteForm.clean(form) | Không gọi validate_invitation_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-07` | Cận biên | len(data["subject"]) == 1 (min+1), len(data["text"]) == 0 | super().clean() trả về {"subject": "a", "text": ""} | SpeakerInviteForm.clean(form) | Chỉ gọi validate_invitation_text("a", placeholders, require_invitation_link=False), trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-186-BB-08` | Cận biên | len(data["subject"]) == 0, len(data["text"]) == 1 (min+1) | super().clean() trả về {"subject": "", "text": "b"} | SpeakerInviteForm.clean(form) | Chỉ gọi validate_invitation_text("b", placeholders, require_invitation_link=True), trả về data | Đúng như kết quả mong đợi | **Pass** |
