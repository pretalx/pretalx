# Kiểm thử Hộp đen hợp nhất — V2-364 (`SpeakerLoginInfoForm.save`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_364_SpeakerLoginInfoForm_save.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Self.changed_data | P1: chứa "contact_email" → cập nhật speaker.email, lưu và gọi apply_speaker_profile_changes; P2: không chứa "contact_email" → chỉ gọi super().save() | không có |
| Self.cleaned_data.get("contact_email") | P1: chuỗi không rỗng → gán speaker.email bằng chuỗi mới; P2: chuỗi rỗng "" hoặc None → gán speaker.email = None | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-364-BB-01` | Phân hoạch | changed_data: P1; contact_email: P1 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["contact_email"], cleaned_data={"contact_email": "new@ex.com"}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email == "new@ex.com"; gọi speaker.save(update_fields=["email"]); gọi apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com") | Đúng như kết quả mong đợi | **Pass** |
| `V2-364-BB-02` | Phân hoạch | changed_data: P1; contact_email: P2 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["contact_email"], cleaned_data={"contact_email": ""}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email is None; gọi speaker.save(update_fields=["email"]); gọi apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com") | Đúng như kết quả mong đợi | **Pass** |
| `V2-364-BB-03` | Phân hoạch | changed_data: P2 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["email"], cleaned_data={"email": "u@ex.com"}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email == "old@ex.com" (không đổi); không gọi speaker.save và apply_speaker_profile_changes | Đúng như kết quả mong đợi | **Pass** |
