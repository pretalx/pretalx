# U124 · `QuestionOrgaForm._get_pending_option_count`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/question.py`](../../../../src/pretalx/submission/interfaces/forms/question.py) dòng 484–496 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 4 |
| File test | [`test_U124_QuestionOrgaForm__get_pending_option_count.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
484      def _get_pending_option_count(self):
485          current = self.instance.options.count() if self.instance.pk else 0
486          if uploaded := self.cleaned_data.get("options"):
487              if self.cleaned_data.get("options_replace"):
488                  return len(uploaded)
489              return current + len(uploaded)
490          if self.option_formset is None or not self.option_formset.is_valid():
491              return current
492          return sum(
493              1
494              for option_data in self.option_formset.cleaned_data
495              if option_data.get("answer") and not option_data.get("DELETE")
496          )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L485–486: if (uploaded := self.cleaned_data.get('options'))"}
  B2{"L487: if self.cleaned_data.get('options_replace')"}
  B3["L488: return len(uploaded)"]
  B4["L489: return current + len(uploaded)"]
  B5{"L490: if self.option_formset is None or not self.option_formset.i…"}
  B6["L491: return current"]
  B7["L492: return sum("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B5
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 --> EXIT
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> EXIT
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L486→L487 (Đúng) | U124-WB-03, U124-WB-01 |
| 2 | L486→L490 (Sai) | U124-WB-02, U124-WB-04 |
| 3 | L487→L488 (Đúng) | U124-WB-01 |
| 4 | L487→L489 (Sai) | U124-WB-03 |
| 5 | L490→L491 (Đúng) | U124-WB-02 |
| 6 | L490→L492 (Sai) | U124-WB-04 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U124-WB-01 | pk=1; existing_count=3; cleaned_data={'options': ['a', 'b'], 'options_replace': True}; formset=None | expected=2 ¦ assert form._get_pending_option_count() == expected | L486→L487 (Đúng); L487→L488 (Đúng) | Pass |
| U124-WB-02 | pk=1; existing_count=4; cleaned_data={}; formset=None | expected=4 ¦ assert form._get_pending_option_count() == expected | L486→L490 (Sai); L490→L491 (Đúng) | Pass |
| U124-WB-03 | pk=1; existing_count=3; cleaned_data={'options': ['a', 'b'], 'options_replace': False}; formset=None | expected=5 ¦ assert form._get_pending_option_count() == expected | L486→L487 (Đúng); L487→L489 (Sai) | Pass |
| U124-WB-04 | pk=1; existing_count=4; cleaned_data={}; formset=namespace(is_valid=<function <lambda> at 0x00000259305344A0>, cleaned_data=[{'a… | expected=1 ¦ assert form._get_pending_option_count() == expected | L486→L490 (Sai); L490→L492 (Sai) | Pass |

Test tương ứng (pytest node id):

- U124-WB-01: `Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-3-cleaned_data0-None-2]`
- U124-WB-02: `Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-4-cleaned_data3-None-4]`
- U124-WB-03: `Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-3-cleaned_data1-None-5]`
- U124-WB-04: `Unit/bo_test_c2/test_U124_QuestionOrgaForm__get_pending_option_count.py::test_question_orga_form_get_pending_option_count[1-4-cleaned_data5-formset5-1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
