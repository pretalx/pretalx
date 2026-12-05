# U067 · `SubmissionOrgaForm._configure_attendee_signup_required`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/submission.py`](../../../../src/pretalx/submission/interfaces/forms/submission.py) dòng 419–454 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 1 |
| File test | [`test_U067_SubmissionOrgaForm__configure_attendee_signup_required.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U067_SubmissionOrgaForm__configure_attendee_signup_required.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
419      def _configure_attendee_signup_required(self):
420          if not self.event.get_feature_flag("attendee_signup"):
421              self.fields.pop("attendee_signup_required", None)
422              return
423          field = self.fields.get("attendee_signup_required")
424          if not field:
425              return
426          required_label = _("Requires signup")
427          not_required_label = _("No signup")
428          track = self.instance.track if self.instance.track_id else None
429          submission_type = (
430              self.instance.submission_type if self.instance.submission_type_id else None
431          )
432          inherited_default = bool(track and track.attendee_signup_required) or bool(
433              submission_type and submission_type.attendee_signup_required
434          )
435          empty_label = _("Default (currently: {value})").format(
436              value=required_label if inherited_default else not_required_label
437          )
438          field.choices = [
439              ("unknown", empty_label),
440              ("true", required_label),
441              ("false", not_required_label),
442          ]
443          if (
444              not self.instance._state.adding
445              and self.instance.attendee_signup_required is True
446          ):
447              self.initial["attendee_signup_required"] = "true"
448          elif (
449              not self.instance._state.adding
450              and self.instance.attendee_signup_required is False
451          ):
452              self.initial["attendee_signup_required"] = "false"
453          else:
454              self.initial["attendee_signup_required"] = "unknown"
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L420: if not self.event.get_feature_flag('attendee_signup')"}
  B2["L421–422: self.fields.pop(#quot;attende… … return"]
  B3{"L423–424: if not field"}
  B4["L425: return"]
  B5{"L426–443: if not self.instance._state.adding and self.instance.attend…"}
  B6["L447: self.initial[#quot;attendee_signup_required#quot;] = #quot;true#quot;"]
  B7{"L448: if not self.instance._state.adding and self.instance.attend…"}
  B8["L452: self.initial[#quot;attendee_signup_required#quot;] = #quot;false#quot;"]
  B9["L454: self.initial[#quot;attendee_signup_required#quot;] = #quot;unknown#quot;"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L420→L421 (Đúng) | U067-WB-01 |
| 2 | L420→L423 (Sai) | U067-WB-01 |
| 3 | L424→L425 (Đúng) | U067-WB-01 |
| 4 | L424→L426 (Sai) | U067-WB-01 |
| 5 | L443→L447 (Đúng) | U067-WB-01 |
| 6 | L443→L448 (Sai) | U067-WB-01 |
| 7 | L448→L452 (Đúng) | U067-WB-01 |
| 8 | L448→L454 (Sai) | U067-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U067-WB-01 | Kịch bản dựng trong test: submission orga form configure attendee signup required branches | assert "attendee_signup_required" not in form.fields; assert form.initial["attendee_signup_required"] == expected; assert len(field.choices) == 3 | L420→L421 (Đúng); L420→L423 (Sai); L424→L425 (Đúng); L424→L426 (Sai); L443→L447 (Đúng); L443→L448 (Sai); L448→L452 (Đúng); L448→L454 (Sai) | Pass |

Test tương ứng (pytest node id):

- U067-WB-01: `Unit/bo_test_c2/test_U067_SubmissionOrgaForm__configure_attendee_signup_required.py::test_submission_orga_form_configure_attendee_signup_required_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
