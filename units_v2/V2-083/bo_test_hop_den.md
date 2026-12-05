# Bộ kiểm thử Hộp đen hợp nhất — V2-083 (`AddSpeakerForm.clean_speaker`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_083_AddSpeakerForm_clean_speaker.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.cleaned_data.get("speaker")`, `self.standalone`, `Kết quả tra cứu SpeakerProfile (khi profile: và standalone=False)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.cleaned_data.get("speaker")` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: None / "" / chỉ khoảng trắng "   " → None; P2: Tiền tố "profile:<code>" → tra cứu SpeakerProfile; P3: Email hợp lệ (vd "user@example.com") → trả về email | P4: Chuỗi không có tiền tố "profile:" và không phải email hợp lệ (vd "not-an-email") → ValidationError | không có biên số – chỉ phân hoạch |
| `self.standalone` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: False → cho phép tra cứu "profile:"; P2: True (khi đầu vào là "profile:" → ValidationError) | không có | không có biên số – chỉ phân hoạch |
| `Kết quả tra cứu SpeakerProfile (khi profile: và standalone=False)` | collection / int (ε = 1 phần tử) | kích thước giữa miền hợp lệ | P1: Tìm thấy profile → trả về profile | P2: Không tìm thấy (None) → ValidationError | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-083-BB-01` | Phân hoạch | speaker: P1 (None / "   ") | cleaned_data={"speaker": "   "}, standalone=False | AddSpeakerForm.clean_speaker(form) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-02` | Phân hoạch | speaker: P2; standalone: P2 (True) | cleaned_data={"speaker": "profile:ABC123"}, standalone=True | AddSpeakerForm.clean_speaker(form) | Ném ValidationError("This speaker already exists.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-03` | Phân hoạch | speaker: P2; standalone: P1 (False); profile: P1 | cleaned_data={"speaker": "  profile:ABC123  "}, standalone=False, ORM trả về fake_profile | AddSpeakerForm.clean_speaker(form) | Truy vấn code__iexact="ABC123" và trả về fake_profile | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-04` | Phân hoạch | speaker: P2; standalone: P1 (False); profile: P2 (None) | cleaned_data={"speaker": "profile:MISSING"}, standalone=False, ORM trả về None | AddSpeakerForm.clean_speaker(form) | Ném ValidationError("This speaker profile does not exist (anymore).") | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-05` | Phân hoạch | speaker: P3 (email hợp lệ) | cleaned_data={"speaker": "  alice@example.com  "}, standalone=True | AddSpeakerForm.clean_speaker(form) | Trả về "alice@example.com" | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-06` | Phân hoạch | speaker: P4 (email không hợp lệ) | cleaned_data={"speaker": "invalid-email"}, standalone=False | AddSpeakerForm.clean_speaker(form) | Ném forms.ValidationError | Đúng như kết quả mong đợi | **Pass** |
