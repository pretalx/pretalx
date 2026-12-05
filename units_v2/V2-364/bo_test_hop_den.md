# Bộ kiểm thử Hộp đen hợp nhất — V2-364 (`SpeakerLoginInfoForm.save`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_364_SpeakerLoginInfoForm_save.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `self.changed_data`, `self.cleaned_data.get("contact_email")`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `self.changed_data` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chứa "contact_email" → cập nhật speaker.email, lưu và gọi apply_speaker_profile_changes; P2: không chứa "contact_email" → chỉ gọi super().save() | không có | không có biên số – chỉ phân hoạch |
| `self.cleaned_data.get("contact_email")` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chuỗi không rỗng → gán speaker.email bằng chuỗi mới; P2: chuỗi rỗng "" hoặc None → gán speaker.email = None | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (3 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-364-BB-01` | Phân hoạch | changed_data: P1; contact_email: P1 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["contact_email"], cleaned_data={"contact_email": "new@ex.com"}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email == "new@ex.com"; gọi speaker.save(update_fields=["email"]); gọi apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com") | Đúng như kết quả mong đợi | **Pass** |
| `V2-364-BB-02` | Phân hoạch | changed_data: P1; contact_email: P2 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["contact_email"], cleaned_data={"contact_email": ""}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email is None; gọi speaker.save(update_fields=["email"]); gọi apply_speaker_profile_changes(speaker, ["email"], old_email="old@ex.com") | Đúng như kết quả mong đợi | **Pass** |
| `V2-364-BB-03` | Phân hoạch | changed_data: P2 | transaction.Atomic, LoginInfoForm.save, apply_speaker_profile_changes được stub | changed_data=["email"], cleaned_data={"email": "u@ex.com"}, speaker.email="old@ex.com" | Gọi super().save(); speaker.email == "old@ex.com" (không đổi); không gọi speaker.save và apply_speaker_profile_changes | Đúng như kết quả mong đợi | **Pass** |
