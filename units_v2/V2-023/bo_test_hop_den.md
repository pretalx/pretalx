# Bộ kiểm thử Hộp đen hợp nhất — V2-023 (`AddSpeakerForm.clean`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_023_AddSpeakerForm_clean.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `data['speaker']`, `data['email']`, `data['send_invite']`, `data['name'] & data['confirm_email_less'] (khi không có email)`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `data['speaker']` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: SpeakerProfile (is_managed=True, có effective_email); P2: SpeakerProfile (is_managed=False hoặc không gửi invite); P3: chuỗi email; P4: None/rỗng | P5: SpeakerProfile (is_managed=True, effective_email rỗng, khi send_invite=True) → lỗi send_invite | không có biên số |
| `data['email']` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: có email (hoặc được sao chép từ speaker); P2: rỗng | — | không có biên số |
| `data['send_invite']` | datetime (ε = 1 giây) | mốc thời gian giữa khoảng hợp lệ | P1: True; P2: False | — | không có biên số (bool) |
| `data['name'] & data['confirm_email_less'] (khi không có email)` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: name rỗng; P2: có name và confirm_email_less=True | P3: có name và confirm_email_less=False → lỗi confirm_email_less | không có biên số |

## 3. Bảng Test Case Hộp đen hợp nhất (7 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-023-BB-01` | Phân hoạch | speaker: P5; send_invite: P1 | SpeakerProfile(is_managed=True, effective_email='') | {'speaker': spk, 'send_invite': True} | Thêm lỗi ở 'send_invite', không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-02` | Phân hoạch | speaker: P1; send_invite: P1 | SpeakerProfile(is_managed=True, effective_email='a@b.com') | {'speaker': spk, 'send_invite': True} | Không lỗi, gọi _validate_invite_text(data), trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-03` | Phân hoạch | speaker: P2; send_invite: P2 | SpeakerProfile(is_managed=False, effective_email='') | {'speaker': spk, 'send_invite': False} | Không lỗi, không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-04` | Phân hoạch | speaker: P3; send_invite: P1 | — | {'speaker': 'new@b.com', 'send_invite': True} | data['email'] == 'new@b.com', gọi _validate_invite_text(data), không lỗi | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-05` | Phân hoạch | speaker: P4; email: P1; send_invite: P2 | — | {'speaker': None, 'email': 'e@b.com', 'send_invite': False} | Không lỗi, không gọi _validate_invite_text, trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-06` | Phân hoạch | speaker: P4; email: P2; name & confirm: P3 | — | {'speaker': None, 'email': '', 'name': 'Alice', 'confirm_email_less': False} | Thêm lỗi ở 'confirm_email_less', trả về data | Đúng như kết quả mong đợi | **Pass** |
| `V2-023-BB-07` | Phân hoạch | speaker: P4; email: P2; name & confirm: P2 | — | {'speaker': None, 'email': '', 'name': 'Alice', 'confirm_email_less': True} | Không lỗi, trả về data | Đúng như kết quả mong đợi | **Pass** |
