# U018 · `get_mail_context`

**Đã phủ đủ C2: 14/14 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/mail/domain/context.py`](../../../../src/pretalx/mail/domain/context.py) dòng 85–121 |
| Độ phức tạp Radon (CC) | 20 |
| CFG | N = 16 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 7 + 1 = 8 (= E − N + 2 = 22 − 16 + 2) |
| Nhánh C2 | 14/14 |
| Số test case | 3 |
| File test | [`test_mail_domain_context_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_mail_domain_context_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 85  def get_mail_context(*, safe_extra_context=None, **kwargs):
 86      """Resolve registered mail placeholders satisfied by ``kwargs`` and return
 87      them as a :class:`MailContext`, merged with ``safe_extra_context``.
 88      ``safe_extra_context`` values must be pre-sanitised. Only ``SafeString``,
 89      ``EmailAlternativeString``, ``UrlString``, and numeric types are permitted."""
 90      _validate_safe_extra_context(safe_extra_context)
 91      if safe_extra_context:
 92          safe_extra_context = {
 93              key: (
 94                  mark_safe(value.full())  # noqa: S308  -- urlman-built internal URL
 95                  if isinstance(value, UrlString)
 96                  else value
 97              )
 98              for key, value in safe_extra_context.items()
 99          }
100      kwargs = {key: value for key, value in kwargs.items() if value is not None}
101      event = kwargs.get("event")
102      if "submission" in kwargs and "slot" not in kwargs:
103          slot = kwargs["submission"].slot
104          if slot and slot.start and slot.room:
105              kwargs["slot"] = kwargs["submission"].slot
106      degrade_account_links = "user" in kwargs and not recipient_account(kwargs["user"])
107      registered = {}
108      values = {}
109      for _recv, placeholders in register_mail_placeholders.send(sender=event):
110          placeholder_list = (
111              placeholders if isinstance(placeholders, (list, tuple)) else [placeholders]
112          )
113          for placeholder in placeholder_list:
114              if all(required in kwargs for required in placeholder.required_context):
115                  if placeholder.account_required and degrade_account_links:
116                      values[placeholder.identifier] = ""
117                  else:
118                      registered[placeholder.identifier] = placeholder
119      if safe_extra_context:
120          values.update(safe_extra_context)
121      return MailContext(context_args=kwargs, placeholders=registered, values=values)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L90–102: if 'submission' in kwargs and 'slot' not in kwargs"}
  B2{"L103–104: if slot and slot.start and slot.room"}
  B3["L105: kwargs[#quot;slot#quot;] = kwargs[#quot;submission#quot;].slot"]
  B4["L106–108: degrade_account_links = #quot… … values = {}"]
  B5{"L109: for (_recv, placeholders) in register_mail_placeholders.sen…"}
  B6["L110: placeholder_list = ("]
  B7{"L113: for placeholder in placeholder_list"}
  B8{"L114: if all((required in kwargs for required in placeholder.requ…"}
  B9{"L115: if placeholder.account_required and degrade_account_links"}
  B10["L116: values[placeholder.identifier] = #quot;#quot;"]
  B11["L118: registered[placeholder.identifier] = placeholder"]
  B12{"L119: if safe_extra_context"}
  B13["L120: values.update(safe_extra_context)"]
  B14["L121: return MailContext(context_args=kwargs, placeholders=regist…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B4
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B4
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B12
  B6 --> B7
  B7 -- thoát vòng lặp --> B5
  B7 -- lặp --> B8
  B8 -- Sai --> B7
  B8 -- Đúng --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B7
  B11 --> B7
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L102→L103 (Đúng) | U018-WB-03, U018-WB-01 |
| 2 | L102→L106 (Sai) | U018-WB-02 |
| 3 | L104→L105 (Đúng) | U018-WB-01 |
| 4 | L104→L106 (Sai) | U018-WB-03 |
| 5 | L109→L110 (lặp) | U018-WB-03, U018-WB-01 |
| 6 | L109→L119 (thoát vòng lặp) | U018-WB-03, U018-WB-02, U018-WB-01 |
| 7 | L113→L109 (thoát vòng lặp) | U018-WB-03, U018-WB-01 |
| 8 | L113→L114 (lặp) | U018-WB-03, U018-WB-01 |
| 9 | L114→L113 (Sai) | U018-WB-01 |
| 10 | L114→L115 (Đúng) | U018-WB-03, U018-WB-01 |
| 11 | L115→L116 (Đúng) | U018-WB-01 |
| 12 | L115→L118 (Sai) | U018-WB-03, U018-WB-01 |
| 13 | L119→L120 (Đúng) | U018-WB-01 |
| 14 | L119→L121 (Sai) | U018-WB-03, U018-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U018-WB-01 | Kịch bản dựng trong test: resolves placeholders slot and extra context | assert ctx.context_args == { "event": event, "submission": submission, "slot": slot, "user": user, }; assert ctx.placeholders == {"event_name": p_single, "slot_room": p_slot}; assert ctx.context["account_link"] == ""; … (+2 assert) | L102→L103 (Đúng); L104→L105 (Đúng); L109→L110 (lặp); L109→L119 (thoát vòng lặp); L113→L109 (thoát vòng lặp); L113→L114 (lặp); L114→L113 (Sai); L114→L115 (Đúng); L115→L116 (Đúng); L115→L118 (Sai); L119→L120 (Đúng) | Pass |
| U018-WB-02 | Kịch bản dựng trong test: preserves explicit slot and handles empty kwargs | assert ctx.context_args["slot"] is explicit_slot; assert ctx.placeholders == {}; assert ctx.context == {} | L102→L106 (Sai); L109→L119 (thoát vòng lặp); L119→L121 (Sai) | Pass |
| U018-WB-03 | slot=None | expected_has_slot=False ¦ assert ("slot" in ctx.context_args) is expected_has_slot; assert "account_link" in ctx.placeholders; assert "account_link" not in ctx.context | L102→L103 (Đúng); L104→L106 (Sai); L109→L110 (lặp); L109→L119 (thoát vòng lặp); L113→L109 (thoát vòng lặp); L113→L114 (lặp); L114→L115 (Đúng); L115→L118 (Sai); L119→L121 (Sai) | Pass |

Test tương ứng (pytest node id):

- U018-WB-01: `Unit/whitebox/test_mail_domain_context_units.py::test_get_mail_context_resolves_placeholders_slot_and_extra_context`
- U018-WB-02: `Unit/whitebox/test_mail_domain_context_units.py::test_get_mail_context_preserves_explicit_slot_and_handles_empty_kwargs`
- U018-WB-03: `Unit/whitebox/test_mail_domain_context_units.py::test_get_mail_context_skips_incomplete_submission_slot_and_keeps_account_links[None-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
