# U079 · `MailSettingsForm.clean` — Bộ test Giá trị biên & Cận biên (BVA)

- Source File: `src/pretalx/mail/interfaces/forms/config.py` (dòng 92–146)
- Test File: `kiemthu_tests/Unit/bo_test_bien/test_U079_MailSettingsForm_clean.py`


## Phạm vi kiểm thử (Kiểm thử biến gì, như thế nào)

- **Biến đầu vào được xét biên** (chỉ xét biến truyền vào, **không** xét biến cục bộ): `smtp_password`.
- **Biến đầu vào KHÔNG xét biên** (kiểu `bool`/đối tượng/rời rạc — giữ cố định ở giá trị **`Norm`** khi chạy bộ biên): `smtp_use_custom`, `smtp_host`, `mail_from`, `smtp_use_tls/ssl`.
- **Phương pháp**: **Biên mạnh (Robust BVA)** lấy đủ mốc biên `B` và 2 cận biên `B - ε`, `B + ε` (bỏ điểm bất khả thi về cấu trúc như `len = -1`), kết hợp **Phân hoạch yếu** theo nguyên tắc **One-Factor-at-a-Time (OFAT)** — mỗi test case chỉ thay đổi **1 biến** vào vị trí biên/cận biên, tất cả các biến còn lại giữ giá trị **`Norm`**.

## 1. Bảng Xác định Biến xét biên, Norm, Bước ε & Biên mạnh

| Input Variable | Type & Step (`ε`) | Norm (Baseline) | Tested Boundary & Adjacent Values (`{B - ε, B, B + ε}`) | Scope Note |
|---|---|---|---|---|
| `smtp_password` | str / độ dài (int) (`ε = 1 ký tự`) | Giá trị an toàn ở giữa miền hợp lệ (xem cột Precondition/Input) | len placeholder: 23, 24, 25 ký tự '*' | Xét biên mạnh (OFAT) |
| `smtp_use_custom` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `smtp_host` | str / độ dài (int) | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `mail_from` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |
| `smtp_use_tls/ssl` | int / số lượng phần tử | Trạng thái mặc định/hợp lệ (`Norm`) | Không có biên số – chỉ phân hoạch | Giữ cố định ở `Norm` trong OFAT |

## 2. Bảng Test Case Biên & Cận biên (OFAT với Norm)

| Test Case ID | Technique | Boundary | Precondition | Input | Expected Output (EO) | Actual Output | Result |
|---|---|---|---|---|---|---|---|
| U079-BB-09 | Biên | password: 24 '*' (P1) | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*24 | cleaned_data['smtp_password']=='old'; không lỗi | Đúng như kết quả mong đợi | Pass |
| U079-BB-10 | Cận biên | password: 23 '*' | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*23 | cleaned_data['smtp_password']=='*'*23 (coi là mật khẩu mới) | Đúng như kết quả mong đợi | Pass |
| U079-BB-11 | Cận biên | password: 25 '*' | stored_password='old'; data hợp lệ: smtp_use_custom=True, smtp_host='smtp.x.org', mail_from='a@x.org', smtp_use_tls=True, smtp_use_ssl=False | smtp_password='*'*25 | cleaned_data['smtp_password']=='*'*25 | Đúng như kết quả mong đợi | Pass |
