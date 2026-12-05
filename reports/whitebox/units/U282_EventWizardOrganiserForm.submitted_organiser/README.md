# U282 · `EventWizardOrganiserForm.submitted_organiser`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/event/interfaces/forms/event.py`](../../../../src/pretalx/event/interfaces/forms/event.py) dòng 504–512 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U282_EventWizardOrganiserForm_submitted_organiser.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U282_EventWizardOrganiserForm_submitted_organiser.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
503      @property
504      def submitted_organiser(self):
505          if not self.is_bound:
506              return None
507          try:
508              return self.fields["organiser"].clean(
509                  self.data.get(self.add_prefix("organiser"))
510              )
511          except forms.ValidationError:
512              return None
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L505: if not self.is_bound"}
  B2["L506: return None"]
  B3["L507–508: try: … return self.fields[#quot;orga…"]
  B4["L511–512: except forms.ValidationError: … return None"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> EXIT
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L505→L506 (Đúng) | U282-WB-01 |
| 2 | L505→L507 (Sai) | U282-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U282-WB-01 | Kịch bản dựng trong test: event wizard organiser form submitted organiser | assert form.submitted_organiser is None; assert form.submitted_organiser == "cleaned:org-1" | L505→L506 (Đúng); L505→L507 (Sai) | Pass |

Test tương ứng (pytest node id):

- U282-WB-01: `Unit/bo_test_c2/test_U282_EventWizardOrganiserForm_submitted_organiser.py::test_event_wizard_organiser_form_submitted_organiser`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
