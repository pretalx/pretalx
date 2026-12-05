# Kiểm thử Hộp đen hợp nhất — V2-363 (`SpeakerLoginInfoForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File test chạy tự động:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_363_SpeakerLoginInfoForm___init.py`
- **Cách làm:** Chỉ kiểm thử **biến đầu vào truyền vào hàm** (không xét biến nội bộ). Tách rõ phân tích **Biên mạnh** (Mục 1) và **Phân hoạch yếu** (Mục 2), rồi gộp thành **1 bảng test case duy nhất** (Mục 3). Không cấy lỗi.

## 1. Phân tích giá trị biên (Biên mạnh & cận biên)

Hàm này **không có biến đầu vào mang mốc biên số** (các biến đều là Bật/Tắt hoặc trạng thái rời rạc), nên chỉ áp dụng phân hoạch tương đương ở Mục 2.

## 2. Phân tích phân hoạch tương đương (Phân hoạch yếu)

Chia vùng cho **toàn bộ biến đầu vào** (bao gồm cả biến đã xét biên ở Mục 1). Mỗi vùng hợp lệ xuất hiện ít nhất 1 lần; mỗi vùng không hợp lệ kiểm thử riêng lẻ với các biến khác ở mức bình thường.

| Biến đầu vào | Vùng hợp lệ | Vùng không hợp lệ |
|---|---|---|
| Tham số bổ sung["initial"] | P1: không truyền initial (hoặc không có "contact_email") → tự đặt speaker.email; P2: đã có "contact_email" → giữ nguyên | không có |
| Self.fields["email"].disabled | P1: False → cập nhật email.help_text; P2: True → giữ nguyên email.help_text | không có |
| Contact_email.widget.attrs | P1: chưa có "placeholder" → đặt self.user.email; P2: đã có "placeholder" → giữ nguyên | không có |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Kỹ thuật | Biến / Vùng / Biên kiểm thử | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-363-BB-01` | Phân hoạch | initial: P1; email.disabled: P1; attrs: P1 | LoginInfoForm.__init__ được stub tạo self.user và self.fields (email.disabled=False, attrs={}) | SpeakerLoginInfoForm(speaker=speaker) với speaker.email="contact@ex.com", user.email="acct@ex.com" | initial["contact_email"] == "contact@ex.com"; email_change_context == {"event": speaker.event, "orga": False}; email.help_text được cập nhật; old_password.required is False; contact_email.widget.attrs["placeholder"] == "acct@ex.com"; contact_email.help_text chứa "acct@ex.com" | Đúng như kết quả mong đợi | **Pass** |
| `V2-363-BB-02` | Phân hoạch | initial: P2; email.disabled: P2; attrs: P2 | LoginInfoForm.__init__ được stub với email.disabled=True, email.help_text="orig", contact_email.widget.attrs={"placeholder": "custom@ex.com"} | SpeakerLoginInfoForm(speaker=speaker, initial={"contact_email": "override@ex.com"}) | initial["contact_email"] == "override@ex.com"; email.help_text == "orig" (không bị ghi đè); placeholder == "custom@ex.com" (không bị ghi đè); old_password.required is False | Đúng như kết quả mong đợi | **Pass** |
