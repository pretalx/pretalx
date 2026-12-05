# U307 · `_build_boolean`

**C2 = N/A** (coverage.py không ghi nhận nhánh nào). Thay bằng bảng điều kiện: 4/4 kết quả đã phủ.

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/question.py`](../../../../src/pretalx/submission/interfaces/forms/question.py) dòng 70–78 |
| Độ phức tạp Radon (CC) | 3 |
| CFG | N = 3 nút, E = 2 cạnh |
| V(G) = số quyết định + 1 | 0 + 1 = 1 (= E − N + 2 = 2 − 3 + 2) |
| Nhánh C2 | N/A |
| Số test case | 2 |
| File test | [`test_submission_forms_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_forms_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
70  def _build_boolean(*, question, initial, help_text, **kwargs):
71      widget = forms.CheckboxInput(
72          attrs={"required": "required"} if question.required else {}
73      )
74      return forms.BooleanField(
75          widget=widget,
76          help_text=help_text,
77          initial=((initial == "True") if initial else bool(question.default_answer)),
78      )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L71–74: widget = forms.CheckboxInput( … return forms.BooleanField("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> EXIT
```

## 3. Bảng điều kiện (thay cho C2)

Lý do không có nhánh: quyết định nằm trong một biểu thức (`and`/`or`, `x if c else y`, comprehension); coverage.py chỉ đo bước nhảy giữa hai dòng nên không thấy.

| # | Điều kiện | Loại | Kết quả 1 | Kết quả 2 |
|---:|---|---|---|---|
| 1 | `question.required` (L72) | biểu thức ba ngôi | Đúng: U307-WB-02 | Sai: U307-WB-01 |
| 2 | `initial` (L77) | biểu thức ba ngôi | Đúng: U307-WB-02 | Sai: U307-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Điều kiện phủ | Thực tế |
|---|---|---|---|---|
| U307-WB-01 | required=False; initial=''; default_answer='' | expected_initial=False; expected_req_attr=None ¦ assert isinstance(field, forms.BooleanField); assert field.initial is expected_initial; assert field.widget.attrs.get("required") == expected_req_attr | question.required = Sai; initial = Sai | Pass |
| U307-WB-02 | required=True; initial='True'; default_answer='' | expected_initial=True; expected_req_attr='required' ¦ assert isinstance(field, forms.BooleanField); assert field.initial is expected_initial; assert field.widget.attrs.get("required") == expected_req_attr | question.required = Đúng; initial = Đúng | Pass |

Test tương ứng (pytest node id):

- U307-WB-01: `Unit/whitebox/test_submission_forms_question_units.py::test_build_boolean_sets_required_attr_and_initial[False---False-None]`
- U307-WB-02: `Unit/whitebox/test_submission_forms_question_units.py::test_build_boolean_sets_required_attr_and_initial[True-True--True-required]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
