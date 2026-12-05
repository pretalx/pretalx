# U287 · `TestMailView.post`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/admin.py`](../../../../src/pretalx/orga/views/admin.py) dòng 69–106 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 7 nút, E = 7 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 7 − 7 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 2 |
| File test | [`test_U287_TestMailView_post.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U287_TestMailView_post.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 69      def post(self, request, *args, **kwargs):
 70          if not settings.ADMINS:
 71              messages.error(
 72                  request,
 73                  _(
 74                      "No administrator email addresses are configured. "
 75                      "Please set the 'email' option in the [logging] section of your configuration."
 76                  ),
 77              )
 78              return redirect(reverse("orga:admin.dashboard"))
 79  
 80          admin_emails = list(settings.ADMINS)
 81  
 82          try:
 83              task_send_transient.apply(
 84                  kwargs={
 85                      "to": admin_emails,
 86                      "subject": str(_("pretalx test email")),
 87                      "body": str(
 88                          _(
 89                              "This is a test email from pretalx to verify your system email configuration is working correctly."
 90                          )
 91                      ),
 92                      "html": None,
 93                  }
 94              )
 95              messages.success(
 96                  request,
 97                  _("Test email sent successfully to: {emails}").format(
 98                      emails=", ".join(admin_emails)
 99                  ),
100              )
101          except (OSError, smtplib.SMTPException) as e:
102              messages.error(
103                  request, _("Failed to send test email: {error}").format(error=str(e))
104              )
105  
106          return redirect(reverse("orga:admin.dashboard"))
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L70: if not settings.ADMINS"}
  B2["L71–78: messages.error( … return redirect(reverse(#quot…"]
  B3["L80–95: admin_emails = list(settings.… … messages.success("]
  B4["L101–102: except (OSError, smtplib.SMTP… … messages.error("]
  B5["L106: return redirect(reverse(#quot;orga:admin.dashboard#quot;))"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L70→L71 (Đúng) | U287-WB-02 |
| 2 | L70→L80 (Sai) | U287-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U287-WB-01 | exc=OSError('network down') | assert response.status_code == 302; assert response.url == reverse("orga:admin.dashboard"); assert recorded["success"] == []; … (+2 assert) | L70→L80 (Sai) | Pass |
| U287-WB-02 | Kịch bản dựng trong test: test mail view post without admins shows error | assert response.status_code == 302; assert response.url == reverse("orga:admin.dashboard"); assert len(recorded["error"]) == 1; … (+2 assert) | L70→L71 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U287-WB-01: `Unit/bo_test_c2/test_U287_TestMailView_post.py::test_test_mail_view_post_logs_error_when_send_fails[exc0]`
- U287-WB-02: `Unit/bo_test_c2/test_U287_TestMailView_post.py::test_test_mail_view_post_without_admins_shows_error`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
