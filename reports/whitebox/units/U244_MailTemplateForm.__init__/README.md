# U244 · `MailTemplateForm.__init__`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/interfaces/forms/template.py`](../../../../src/pretalx/mail/interfaces/forms/template.py) dòng 19–29 |
| Độ phức tạp Radon (CC) | 4 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 3 |
| File test | [`test_U244_MailTemplateForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U244_MailTemplateForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
19      def __init__(self, *args, **kwargs):
20          event = kwargs.pop("event", None) or getattr(self, "event", None)
21          if event is None:
22              raise TypeError("MailTemplateForm requires `event`")
23          self.event = event
24          kwargs["locales"] = event.locales
25          super().__init__(*args, **kwargs)
26          if not self.instance.event_id:
27              self.instance.event = event
28          self.fields["subject"].required = True
29          self.fields["text"].required = True
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L20–21: if event is None"}
  B2["L22: raise TypeError(#quot;MailTemplateForm requires 'event'#quot;)"]
  B3{"L23–26: if not self.instance.event_id"}
  B4["L27: self.instance.event = event"]
  B5["L28–29: self.fields[#quot;subject#quo… … self.fields[#quot;text#quot;]…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L21→L22 (Đúng) | U244-WB-02 |
| 2 | L21→L23 (Sai) | U244-WB-03, U244-WB-01 |
| 3 | L26→L27 (Đúng) | U244-WB-03 |
| 4 | L26→L28 (Sai) | U244-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U244-WB-01 | Kịch bản dựng trong test: mail template form init preserves existing instance event | assert form.instance.event is None | L21→L23 (Sai); L26→L28 (Sai) | Pass |
| U244-WB-02 | Kịch bản dựng trong test: mail template form init requires event | ném TypeError | L21→L22 (Đúng) | Pass |
| U244-WB-03 | Kịch bản dựng trong test: mail template form init sets event and required fields | assert form.event is event; assert captured["kwargs"]["locales"] == ["en", "de"]; assert form.instance.event is event; … (+2 assert) | L21→L23 (Sai); L26→L27 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U244-WB-01: `Unit/bo_test_c2/test_U244_MailTemplateForm___init.py::test_mail_template_form_init_preserves_existing_instance_event`
- U244-WB-02: `Unit/bo_test_c2/test_U244_MailTemplateForm___init.py::test_mail_template_form_init_requires_event`
- U244-WB-03: `Unit/bo_test_c2/test_U244_MailTemplateForm___init.py::test_mail_template_form_init_sets_event_and_required_fields`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
