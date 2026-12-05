# U285 · `MailSettingsForm.__init__`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/interfaces/forms/config.py`](../../../../src/pretalx/mail/interfaces/forms/config.py) dòng 86–90 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 4 nút, E = 4 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 4 − 4 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U285_MailSettingsForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U285_MailSettingsForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
86      def __init__(self, *args, **kwargs):
87          super().__init__(*args, **kwargs)
88          self.stored_password = self.fields["smtp_password"].initial or ""
89          if self.stored_password:
90              self.fields["smtp_password"].initial = ENCRYPTED_PASSWORD_PLACEHOLDER
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L87–89: if self.stored_password"}
  B2["L90: self.fields[#quot;smtp_password#quot;].initial = ENCRYPTED_PASSWORD_P…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> EXIT
  B2 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L89→L90 (Đúng) | U285-WB-02 |
| 2 | L89→thoát hàm (Sai) | U285-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U285-WB-01 | initial_password='' | expected_stored=''; expected_initial='' ¦ assert form.stored_password == expected_stored; assert form.fields["smtp_password"].initial == expected_initial | L89→thoát hàm (Sai) | Pass |
| U285-WB-02 | initial_password='secret' | expected_stored='secret'; expected_initial='************************' ¦ assert form.stored_password == expected_stored; assert form.fields["smtp_password"].initial == expected_initial | L89→L90 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U285-WB-01: `Unit/bo_test_c2/test_U285_MailSettingsForm___init.py::test_mail_settings_form_init_masks_stored_password[--]`
- U285-WB-02: `Unit/bo_test_c2/test_U285_MailSettingsForm___init.py::test_mail_settings_form_init_masks_stored_password[secret-secret-************************]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
