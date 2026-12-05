# U197 · `SubmissionOrgaForm.clean`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/submission.py`](../../../../src/pretalx/submission/interfaces/forms/submission.py) dòng 474–499 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 9 nút, E = 10 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 10 − 9 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 1 |
| File test | [`test_submission_forms_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_forms_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
474      def clean(self):
475          data = super().clean()
476          start = data.get("start")
477          end = data.get("end")
478          room = data.get("room")
479          try:
480              validate_slot_time_range(start=start, end=end)
481          except forms.ValidationError as exc:
482              self.add_error("end", exc)
483          if room and not start:
484              self.add_error(
485                  "room",
486                  forms.ValidationError(
487                      _(
488                          "You cannot assign a room without setting the start time as well."
489                      )
490                  ),
491              )
492          if start and not room:
493              self.add_error(
494                  "start",
495                  forms.ValidationError(
496                      _("You cannot set a start time without assigning the room as well.")
497                  ),
498              )
499          return data
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L475–480: data = super().clean() … validate_slot_time_range(star…"]
  B2["L481–482: except forms.ValidationError … … self.add_error(#quot;end#quot…"]
  B3{"L483: if room and (not start)"}
  B4["L484: self.add_error("]
  B5{"L492: if start and (not room)"}
  B6["L493: self.add_error("]
  B7["L499: return data"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B3
  B2 --> B3
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L483→L484 (Đúng) | U197-WB-01 |
| 2 | L483→L492 (Sai) | U197-WB-01 |
| 3 | L492→L493 (Đúng) | U197-WB-01 |
| 4 | L492→L499 (Sai) | U197-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U197-WB-01 | Kịch bản dựng trong test: submission orga form clean branches | assert [field for field, _ in errors] == ["end", "start"]; assert [field for field, _ in errors] == ["room"]; assert errors == []; … (+1 assert) | L483→L484 (Đúng); L483→L492 (Sai); L492→L493 (Đúng); L492→L499 (Sai) | Pass |

Test tương ứng (pytest node id):

- U197-WB-01: `Unit/whitebox/test_submission_forms_submission_units.py::test_submission_orga_form_clean_branches`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
