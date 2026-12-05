# U249 · `MailDetail.form_valid`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/views/mails.py`](../../../../src/pretalx/orga/views/mails.py) dòng 329–348 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 3 |
| File test | [`test_U249_MailDetail_form_valid.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U249_MailDetail_form_valid.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
329      def form_valid(self, form):
330          form.instance.event = self.request.event
331          result = super().form_valid(form)
332          action = form.data.get("form", "save")
333          if action == "send":
334              errors = get_send_mail_exceptions(self.request)
335              if errors:
336                  for error in errors:
337                      messages.error(self.request, error)
338                  return redirect(self.get_success_url())
339              send_draft(form.instance)
340              messages.success(self.request, _("The email has been sent."))
341          else:  # action == 'save'
342              messages.success(
343                  self.request,
344                  _(
345                      "The email has been saved. When you send it, the updated text will be used."
346                  ),
347              )
348          return result
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L330–333: if action == 'send'"}
  B2{"L334–335: if errors"}
  B3{"L336: for error in errors"}
  B4["L337: messages.error(self.request, error)"]
  B5["L338: return redirect(self.get_success_url())"]
  B6["L339–340: send_draft(form.instance) … messages.success(self.request…"]
  B7["L342: messages.success("]
  B8["L348: return result"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B7
  B2 -- Đúng --> B3
  B2 -- Sai --> B6
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B5
  B4 --> B3
  B5 --> EXIT
  B6 --> B8
  B7 --> B8
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L333→L334 (Đúng) | U249-WB-01, U249-WB-03 |
| 2 | L333→L342 (Sai) | U249-WB-02 |
| 3 | L335→L336 (Đúng) | U249-WB-01 |
| 4 | L335→L339 (Sai) | U249-WB-03 |
| 5 | L336→L337 (lặp) | U249-WB-01 |
| 6 | L336→L338 (thoát vòng lặp) | U249-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U249-WB-01 | Kịch bản dựng trong test: mail detail form valid send action with errors | assert result.status_code == 302; assert result.url == "/orga/event/mails/outbox/"; assert recorded["error"] == ["Err 1", "Err 2"]; … (+2 assert) | L333→L334 (Đúng); L335→L336 (Đúng); L336→L337 (lặp); L336→L338 (thoát vòng lặp) | Pass |
| U249-WB-02 | Kịch bản dựng trong test: mail detail form valid save action | assert result == "super-response"; assert form.instance.event is event; assert recorded["send_draft"] == []; … (+2 assert) | L333→L342 (Sai) | Pass |
| U249-WB-03 | Kịch bản dựng trong test: mail detail form valid send action success | assert result == "super-response"; assert recorded["send_draft"] == [form.instance]; assert len(recorded["success"]) == 1; … (+2 assert) | L333→L334 (Đúng); L335→L339 (Sai) | Pass |

Test tương ứng (pytest node id):

- U249-WB-01: `Unit/bo_test_c2/test_U249_MailDetail_form_valid.py::test_mail_detail_form_valid_send_action_with_errors`
- U249-WB-02: `Unit/bo_test_c2/test_U249_MailDetail_form_valid.py::test_mail_detail_form_valid_save_action`
- U249-WB-03: `Unit/bo_test_c2/test_U249_MailDetail_form_valid.py::test_mail_detail_form_valid_send_action_success`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
