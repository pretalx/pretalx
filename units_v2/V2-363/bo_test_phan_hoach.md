# V2-363 · `SpeakerLoginInfoForm.__init__` — Bộ test Phân hoạch (Equivalence Partitioning)

- Source File: `src/pretalx/person/interfaces/forms/auth.py` (dòng 151–173)
- Test File: `kiemthu_tests/Unit_v2/bo_test_phan_hoach/test_V2_363_SpeakerLoginInfoForm___init.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được kiểm thử** (chỉ xét tham số truyền vào / trạng thái `self`/`request` đầu vào, **không** xét biến cục bộ trong thân hàm): ``kwargs["initial"]``, ``self.fields["email"].disabled``, ``contact_email.widget.attrs``.
- **Phương pháp kết hợp**: **Phân hoạch tương đương yếu (Weak Robust ECT)** kết hợp **Biên mạnh (Robust BVA)** dùng chung giá trị chuẩn **`Norm`** (giá trị an toàn ở giữa miền hợp lệ cho mỗi biến nền).
- **Cách chọn giá trị trong bộ Phân hoạch**: mỗi vùng hợp lệ chọn 1 giá trị đại diện nằm **ở giữa vùng** (tránh biên) và xuất hiện **ít nhất 1 lần**; mỗi vùng không hợp lệ được kiểm thử riêng lẻ với các biến còn lại giữ **`Norm`** (Single-Fault / OFAT).
- **Liên kết với bộ test Biên mạnh**: các biến có biên (không có biến mang biên số (chỉ phân hoạch)) được kiểm thử ranh giới `{B - ε, B, B + ε}` tại `bo_test_bien.md`.

## 1. Bảng Phân hoạch (Equivalence Partitioning)

| Input Variable | Valid Partitions | Invalid Partitions | Selected Boundaries |
|---|---|---|---|
| `kwargs["initial"]` | P1: không truyền `initial` (hoặc không có `"contact_email"`) → tự đặt `speaker.email`; P2: đã có `"contact_email"` → giữ nguyên | không có | không có biên số – chỉ phân hoạch |
| `self.fields["email"].disabled` | P1: `False` → cập nhật `email.help_text`; P2: `True` → giữ nguyên `email.help_text` | không có | không có biên số – chỉ phân hoạch (`bool`) |
| `contact_email.widget.attrs` | P1: chưa có `"placeholder"` → đặt `self.user.email`; P2: đã có `"placeholder"` → giữ nguyên | không có | không có biên số – chỉ phân hoạch |

## 2. Bảng Test Case Phân hoạch

| Test Case ID | Partition | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|
| V2-363-BB-01 | `initial`: P1; `email.disabled`: P1; `attrs`: P1 | `LoginInfoForm.__init__` được stub tạo `self.user` và `self.fields` (`email.disabled=False`, `attrs={}`) | `SpeakerLoginInfoForm(speaker=speaker)` với `speaker.email="contact@ex.com"`, `user.email="acct@ex.com"` | `initial["contact_email"] == "contact@ex.com"`; `email_change_context == {"event": speaker.event, "orga": False}`; `email.help_text` được cập nhật; `old_password.required is False`; `contact_email.widget.attrs["placeholder"] == "acct@ex.com"`; `contact_email.help_text` chứa `"acct@ex.com"` | Đúng như kết quả mong đợi | Pass |
| V2-363-BB-02 | `initial`: P2; `email.disabled`: P2; `attrs`: P2 | `LoginInfoForm.__init__` được stub với `email.disabled=True`, `email.help_text="orig"`, `contact_email.widget.attrs={"placeholder": "custom@ex.com"}` | `SpeakerLoginInfoForm(speaker=speaker, initial={"contact_email": "override@ex.com"})` | `initial["contact_email"] == "override@ex.com"`; `email.help_text == "orig"` (không bị ghi đè); `placeholder == "custom@ex.com"` (không bị ghi đè); `old_password.required is False` | Đúng như kết quả mong đợi | Pass |
