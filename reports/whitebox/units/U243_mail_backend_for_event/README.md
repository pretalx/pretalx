# U243 · `mail_backend_for_event`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/smtp.py`](../../../../src/pretalx/mail/domain/smtp.py) dòng 39–57 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 5 nút, E = 5 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 5 − 5 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U243_mail_backend_for_event.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U243_mail_backend_for_event.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
39  def mail_backend_for_event(event, force_custom: bool = False) -> BaseEmailBackend:
40      """Resolve the SMTP backend ``event`` should send through.
41  
42      Returns the event's :class:`CustomSMTPBackend` when its mail settings
43      opt in (or ``force_custom`` is set, used by the SMTP-test view), and
44      the global Django backend otherwise.
45      """
46      if event.mail_settings["smtp_use_custom"] or force_custom:
47          return CustomSMTPBackend(
48              # 600s is the longest client timeout in RFC 5321 §4.5.3.2
49              timeout=10 if force_custom else 600,
50              host=event.mail_settings["smtp_host"],
51              port=event.mail_settings["smtp_port"],
52              username=event.mail_settings["smtp_username"],
53              password=event.mail_settings["smtp_password"],
54              use_tls=event.mail_settings["smtp_use_tls"],
55              use_ssl=event.mail_settings["smtp_use_ssl"],
56          )
57      return mailers.default
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L46: if event.mail_settings['smtp_use_custom'] or force_custom"}
  B2["L47: return CustomSMTPBackend("]
  B3["L57: return mailers.default"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L46→L47 (Đúng) | U243-WB-01 |
| 2 | L46→L57 (Sai) | U243-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U243-WB-01 | smtp_use_custom=False; force_custom=True | expected_timeout=10 ¦ assert result == "custom-backend"; assert captured["timeout"] == expected_timeout; assert captured["host"] == "smtp.custom.org" | L46→L47 (Đúng) | Pass |
| U243-WB-02 | Kịch bản dựng trong test: returns default mailer | assert mail_backend_for_event(event) == "default-backend" | L46→L57 (Sai) | Pass |

Test tương ứng (pytest node id):

- U243-WB-01: `Unit/bo_test_c2/test_U243_mail_backend_for_event.py::test_mail_backend_for_event_returns_custom_backend[False-True-10]`
- U243-WB-02: `Unit/bo_test_c2/test_U243_mail_backend_for_event.py::test_mail_backend_for_event_returns_default_mailer`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
