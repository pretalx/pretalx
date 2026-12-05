# U119 · `form_errors`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/templatetags/form_errors.py`](../../../../src/pretalx/common/templatetags/form_errors.py) dòng 28–52 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 10 nút, E = 12 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 12 − 10 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_common_tt_form_errors_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tt_form_errors_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
27  @register.inclusion_tag("common/forms/errors.html")
28  def form_errors(*forms, fields=True):
29      """Render one error summary covering all given forms.
30  
31      Makes sure form errors do not double-render.
32      """
33      forms = [
34          form
35          for form in _flatten(forms)
36          if not getattr(form, "error_summary_rendered", False)
37      ]
38      errors = []
39      for form in forms:
40          form.error_summary_rendered = True
41          if hasattr(form, "non_form_errors"):
42              errors += list(form.non_form_errors())
43              continue
44          errors += list(form.non_field_errors())
45          for field in form.hidden_fields():
46              errors += list(field.errors)
47      field_errors = (
48          [field for form in forms for field in fields_with_errors(form)]
49          if fields
50          else []
51      )
52      return {"errors": errors, "field_errors": field_errors}
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L33–38: forms = [ … errors = []"]
  B2{"L39: for form in forms"}
  B3{"L40–41: if hasattr(form, 'non_form_errors')"}
  B4["L42–43: errors += list(form.non_form_… … continue"]
  B5["L44: errors += list(form.non_field_errors())"]
  B6{"L45: for field in form.hidden_fields()"}
  B7["L46: errors += list(field.errors)"]
  B8["L47–52: field_errors = ( … return {#quot;errors#quot;: e…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B8
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B2
  B5 --> B6
  B6 -- thoát vòng lặp --> B2
  B6 -- lặp --> B7
  B7 --> B6
  B8 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L39→L40 (lặp) | U119-WB-01 |
| 2 | L39→L47 (thoát vòng lặp) | U119-WB-01 |
| 3 | L41→L42 (Đúng) | U119-WB-01 |
| 4 | L41→L44 (Sai) | U119-WB-01 |
| 5 | L45→L39 (thoát vòng lặp) | U119-WB-01 |
| 6 | L45→L46 (lặp) | U119-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U119-WB-01 | Kịch bản dựng trong test: collects form formset hidden and visible errors | assert result["errors"] == ["form error", "hidden error", "formset error"]; assert result["field_errors"] == [visible_err]; assert regular_form.error_summary_rendered is True; … (+1 assert) | L39→L40 (lặp); L39→L47 (thoát vòng lặp); L41→L42 (Đúng); L41→L44 (Sai); L45→L39 (thoát vòng lặp); L45→L46 (lặp) | Pass |

Test tương ứng (pytest node id):

- U119-WB-01: `Unit/whitebox/test_common_tt_form_errors_units.py::test_form_errors_collects_form_formset_hidden_and_visible_errors`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
