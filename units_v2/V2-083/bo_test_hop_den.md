# Kiểm thử Hộp đen hợp nhất — V2-083 (`AddSpeakerForm.clean_speaker`)

- **File nguồn:** `src/pretalx/orga/forms/submission.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_083_AddSpeakerForm_clean_speaker.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.cleaned_data.get("speaker") | P1: None / "" / chỉ khoảng trắng "   " → None; P2: Tiền tố "profile:<code>" → tra cứu SpeakerProfile; P3: Email hợp lệ (vd "user@example.com") → trả về email | P4: Chuỗi không có tiền tố "profile:" và không phải email hợp lệ (vd "not-an-email") → ValidationError |
| Self.standalone | P1: False → cho phép tra cứu "profile:"; P2: True (khi đầu vào là "profile:" → ValidationError) | không có |
| Kết quả tra cứu SpeakerProfile (khi profile: và standalone=False) | P1: Tìm thấy profile → trả về profile | P2: Không tìm thấy (None) → ValidationError |

## 3. Bảng Test Case Hộp đen hợp nhất (6 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-083-BB-01` | Phân hoạch | speaker: P1 (None / "   ") | cleaned_data={"speaker": "   "}, standalone=False | AddSpeakerForm.clean_speaker(form) | Trả về None | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-02` | Phân hoạch | speaker: P2; standalone: P2 (True) | cleaned_data={"speaker": "profile:ABC123"}, standalone=True | AddSpeakerForm.clean_speaker(form) | Ném ValidationError("This speaker already exists.") | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-03` | Phân hoạch | speaker: P2; standalone: P1 (False); profile: P1 | cleaned_data={"speaker": "  profile:ABC123  "}, standalone=False, ORM trả về fake_profile | AddSpeakerForm.clean_speaker(form) | Truy vấn code__iexact="ABC123" và trả về fake_profile | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-04` | Phân hoạch | speaker: P2; standalone: P1 (False); profile: P2 (None) | cleaned_data={"speaker": "profile:MISSING"}, standalone=False, ORM trả về None | AddSpeakerForm.clean_speaker(form) | Ném ValidationError("This speaker profile does not exist (anymore).") | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-05` | Phân hoạch | speaker: P3 (email hợp lệ) | cleaned_data={"speaker": "  alice@example.com  "}, standalone=True | AddSpeakerForm.clean_speaker(form) | Trả về "alice@example.com" | Đúng như kết quả mong đợi | **Pass** |
| `V2-083-BB-06` | Phân hoạch | speaker: P4 (email không hợp lệ) | cleaned_data={"speaker": "invalid-email"}, standalone=False | AddSpeakerForm.clean_speaker(form) | Ném forms.ValidationError | Đúng như kết quả mong đợi | **Pass** |
