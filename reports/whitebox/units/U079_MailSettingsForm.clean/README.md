# U079 · `MailSettingsForm.clean`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/interfaces/forms/config.py`](../../../../src/pretalx/mail/interfaces/forms/config.py) dòng 92–146 |
| Độ phức tạp Radon (CC) | 12 |
| CFG | N = 14 nút, E = 19 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 19 − 14 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 4 |
| File test | [`test_U079_MailSettingsForm_clean.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 92      def clean(self):
 93          data = self.cleaned_data
 94          password = data.get("smtp_password")
 95          if password == ENCRYPTED_PASSWORD_PLACEHOLDER or (
 96              not password and data.get("smtp_username")
 97          ):
 98              data["smtp_password"] = self.stored_password
 99  
100          if not data.get("smtp_use_custom"):
101              # We don't need to validate all the rest when we don't use a custom email server
102              return data
103  
104          if not data.get("smtp_host"):
105              self.add_error(
106                  "smtp_host",
107                  ValidationError(
108                      self.fields["smtp_host"].error_messages["required"], code="required"
109                  ),
110              )
111          if not data.get("mail_from"):
112              self.add_error(
113                  "mail_from",
114                  ValidationError(
115                      _(
116                          "You have to provide a sender address if you use a custom SMTP server."
117                      )
118                  ),
119              )
120          if data.get("smtp_use_tls") and data.get("smtp_use_ssl"):
121              self.add_error(
122                  "smtp_use_tls",
123                  ValidationError(
124                      _(
125                          "You can activate either SSL or STARTTLS security, but not both at the same time."
126                      )
127                  ),
128              )
129          uses_encryption = data.get("smtp_use_tls") or data.get("smtp_use_ssl")
130          localhost_names = [
131              "127.0.0.1",
132              "::1",
133              "[::1]",
134              "localhost",
135              "localhost.localdomain",
136          ]
137          if not uses_encryption and data.get("smtp_host") not in localhost_names:
138              self.add_error(
139                  "smtp_host",
140                  ValidationError(
141                      _(
142                          "You have to activate either SSL or STARTTLS security if you use a non-local mailserver due to data protection reasons. "
143                          "Your administrator can add an instance-wide bypass. If you use this bypass, please also adjust your Privacy Policy."
144                      )
145                  ),
146              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L93–95: if password == ENCRYPTED_PASSWORD_PLACEHOLDER or (not passw…"}
  B2["L98: data[#quot;smtp_password#quot;] = self.stored_password"]
  B3{"L100: if not data.get('smtp_use_custom')"}
  B4["L102: return data"]
  B5{"L104: if not data.get('smtp_host')"}
  B6["L105: self.add_error("]
  B7{"L111: if not data.get('mail_from')"}
  B8["L112: self.add_error("]
  B9{"L120: if data.get('smtp_use_tls') and data.get('smtp_use_ssl')"}
  B10["L121: self.add_error("]
  B11{"L129–137: if not uses_encryption and data.get('smtp_host') not in loc…"}
  B12["L138: self.add_error("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> EXIT
  B12 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L95→L100 (Sai) | U079-WB-04, U079-WB-01, U079-WB-02 |
| 2 | L95→L98 (Đúng) | U079-WB-03 |
| 3 | L100→L102 (Đúng) | U079-WB-03 |
| 4 | L100→L104 (Sai) | U079-WB-04, U079-WB-01, U079-WB-02 |
| 5 | L104→L105 (Đúng) | U079-WB-02 |
| 6 | L104→L111 (Sai) | U079-WB-04, U079-WB-01 |
| 7 | L111→L112 (Đúng) | U079-WB-02 |
| 8 | L111→L120 (Sai) | U079-WB-04, U079-WB-01 |
| 9 | L120→L121 (Đúng) | U079-WB-02 |
| 10 | L120→L129 (Sai) | U079-WB-04, U079-WB-01 |
| 11 | L137→L138 (Đúng) | U079-WB-04 |
| 12 | L137→thoát hàm (Sai) | U079-WB-01, U079-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U079-WB-01 | host='localhost'; use_tls=False; use_ssl=False | assert errors == [] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→thoát hàm (Sai) | Pass |
| U079-WB-02 | Kịch bản dựng trong test: mail settings form clean reports missing host mail from and both tls ssl | assert [field for field, _ in errors] == [ "smtp_host", "mail_from", "smtp_use_tls", ] | L95→L100 (Sai); L100→L104 (Sai); L104→L105 (Đúng); L111→L112 (Đúng); L120→L121 (Đúng); L137→thoát hàm (Sai) | Pass |
| U079-WB-03 | Kịch bản dựng trong test: mail settings form clean restores empty password when username present | assert result["smtp_password"] == "stored" | L95→L98 (Đúng); L100→L102 (Đúng) | Pass |
| U079-WB-04 | Kịch bản dựng trong test: mail settings form clean requires encryption for non localhost | assert [field for field, _ in errors] == ["smtp_host"] | L95→L100 (Sai); L100→L104 (Sai); L104→L111 (Sai); L111→L120 (Sai); L120→L129 (Sai); L137→L138 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U079-WB-01: `Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_allows_localhost_or_encrypted_remote[localhost-False-False]`
- U079-WB-02: `Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_reports_missing_host_mail_from_and_both_tls_ssl`
- U079-WB-03: `Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_restores_empty_password_when_username_present`
- U079-WB-04: `Unit/bo_test_c2/test_U079_MailSettingsForm_clean.py::test_mail_settings_form_clean_requires_encryption_for_non_localhost`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
