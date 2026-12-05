# Bộ kiểm thử Hộp đen hợp nhất — V2-363 (`SpeakerLoginInfoForm.__init__`)

- **File nguồn:** `src/pretalx/person/interfaces/forms/auth.py`
- **File pytest hộp đen:** `kiemthu_tests/Unit_v2/bo_test_hop_den/test_V2_363_SpeakerLoginInfoForm___init.py`
- **Phương pháp (Giáo trình Kiểm thử phần mềm, Chương 5):**
  - **Phân hoạch lớp tương đương yếu (Weak ECT — Mục 5.3.2.1):** Mỗi lớp hợp lệ xuất hiện ít nhất 1 lần; mỗi lớp không hợp lệ kiểm thử riêng lẻ với các biến còn lại ở `nom` (Mục 5.3.4).
  - **Kiểm thử giá trị biên mạnh (Robust BVA — Mục 5.2.2.1, Hình 5.4):** `{min-, min, min+, nom, max-, max, max+}` (hoặc `{B-ε, B, B+ε}`) theo nguyên tắc OFAT quanh giá trị chuẩn `nom`.
  - **Không cấy lỗi (no mutation testing).**

## 1. Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Nguyên tắc phạm vi:** Chỉ kiểm thử các **biến đầu vào truyền vào** hàm/phương thức (không kiểm thử biến cục bộ trong thân hàm).
- **Biến đầu vào có xét biên mạnh:** Không có biến mang miền biên số — chỉ kiểm thử phân hoạch lớp tương đương yếu.
- **Biến đầu vào chỉ phân hoạch (giữ cố định tại `nom` khi xét biên):** `kwargs["initial"]`, `self.fields["email"].disabled`, `contact_email.widget.attrs`.

## 2. Bảng Phân tích Biến đầu vào (`nom` – Bước `ε` – Phân hoạch – Biên mạnh)

| Input Variable | Type & Step (ε) | nom | Valid Partitions | Invalid Partitions | Robust Boundaries (min-, min, min+, max-, max, max+) |
|---|---|---|---|---|---|
| `kwargs["initial"]` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: không truyền initial (hoặc không có "contact_email") → tự đặt speaker.email; P2: đã có "contact_email" → giữ nguyên | không có | không có biên số – chỉ phân hoạch |
| `self.fields["email"].disabled` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: False → cập nhật email.help_text; P2: True → giữ nguyên email.help_text | không có | không có biên số – chỉ phân hoạch (bool) |
| `contact_email.widget.attrs` | str / độ dài (ε = 1 ký tự) | chuỗi hợp lệ giữa miền | P1: chưa có "placeholder" → đặt self.user.email; P2: đã có "placeholder" → giữ nguyên | không có | không có biên số – chỉ phân hoạch |

## 3. Bảng Test Case Hộp đen hợp nhất (2 ca)

| Test Case ID | Technique | Variable / Partition / Boundary | Precondition | Input | EO | RO (Actual Output) | Result |
|---|---|---|---|---|---|---|---|
| `V2-363-BB-01` | Phân hoạch | initial: P1; email.disabled: P1; attrs: P1 | LoginInfoForm.__init__ được stub tạo self.user và self.fields (email.disabled=False, attrs={}) | SpeakerLoginInfoForm(speaker=speaker) với speaker.email="contact@ex.com", user.email="acct@ex.com" | initial["contact_email"] == "contact@ex.com"; email_change_context == {"event": speaker.event, "orga": False}; email.help_text được cập nhật; old_password.required is False; contact_email.widget.attrs["placeholder"] == "acct@ex.com"; contact_email.help_text chứa "acct@ex.com" | Đúng như kết quả mong đợi | **Pass** |
| `V2-363-BB-02` | Phân hoạch | initial: P2; email.disabled: P2; attrs: P2 | LoginInfoForm.__init__ được stub với email.disabled=True, email.help_text="orig", contact_email.widget.attrs={"placeholder": "custom@ex.com"} | SpeakerLoginInfoForm(speaker=speaker, initial={"contact_email": "override@ex.com"}) | initial["contact_email"] == "override@ex.com"; email.help_text == "orig" (không bị ghi đè); placeholder == "custom@ex.com" (không bị ghi đè); old_password.required is False | Đúng như kết quả mong đợi | **Pass** |
