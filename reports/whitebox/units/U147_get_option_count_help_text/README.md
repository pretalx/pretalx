# U147 · `get_option_count_help_text`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/validators/question.py`](../../../../src/pretalx/submission/validators/question.py) dòng 11–28 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 5 |
| File test | [`test_submission_validators_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_validators_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
11  def get_option_count_help_text(text, min_number, max_number):
12      if not min_number and not max_number:
13          return text
14      text = str(text) + " " if text else ""
15      if min_number and max_number:
16          if min_number == max_number:
17              message = _("Please select exactly {count} options.").format(
18                  count=min_number
19              )
20          else:
21              message = _("Please select between {min} and {max} options.").format(
22                  min=min_number, max=max_number
23              )
24      elif min_number:
25          message = _("Please select at least {min} options.").format(min=min_number)
26      else:
27          message = _("Please select at most {max} options.").format(max=max_number)
28      return (text + str(message)).strip()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L12: if not min_number and (not max_number)"}
  B2["L13: return text"]
  B3{"L14–15: if min_number and max_number"}
  B4{"L16: if min_number == max_number"}
  B5["L17: message = _(#quot;Please select exactly {count} options.#quot;).forma…"]
  B6["L21: message = _(#quot;Please select between {min} and {max} options.…"]
  B7{"L24: if min_number"}
  B8["L25: message = _(#quot;Please select at least {min} options.#quot;).format…"]
  B9["L27: message = _(#quot;Please select at most {max} options.#quot;).format(…"]
  B10["L28: return (text + str(message)).strip()"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B7
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> B10
  B6 --> B10
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L12→L13 (Đúng) | U147-WB-04 |
| 2 | L12→L14 (Sai) | U147-WB-03, U147-WB-01, U147-WB-05, U147-WB-02 |
| 3 | L15→L16 (Đúng) | U147-WB-01, U147-WB-05 |
| 4 | L15→L24 (Sai) | U147-WB-03, U147-WB-02 |
| 5 | L16→L17 (Đúng) | U147-WB-01 |
| 6 | L16→L21 (Sai) | U147-WB-05 |
| 7 | L24→L25 (Đúng) | U147-WB-02 |
| 8 | L24→L27 (Sai) | U147-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U147-WB-01 | text=''; min_number=2; max_number=2 | expected='Please select exactly 2 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L17 (Đúng) | Pass |
| U147-WB-02 | text=''; min_number=2; max_number=None | expected='Please select at least 2 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L24 (Sai); L24→L25 (Đúng) | Pass |
| U147-WB-03 | text=''; min_number=None; max_number=4 | expected='Please select at most 4 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L24 (Sai); L24→L27 (Sai) | Pass |
| U147-WB-04 | text='Base help'; min_number=0; max_number=0 | expected='Base help' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L13 (Đúng) | Pass |
| U147-WB-05 | text='Base help'; min_number=1; max_number=3 | expected='Base help Please select between 1 and 3 options.' ¦ assert get_option_count_help_text(text, min_number, max_number) == expected | L12→L14 (Sai); L15→L16 (Đúng); L16→L21 (Sai) | Pass |

Test tương ứng (pytest node id):

- U147-WB-01: `Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[-2-2-Please select exactly 2 options.]`
- U147-WB-02: `Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[-2-None-Please select at least 2 options.]`
- U147-WB-03: `Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[-None-4-Please select at most 4 options.]`
- U147-WB-04: `Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[Base help-0-0-Base help]`
- U147-WB-05: `Unit/whitebox/test_submission_validators_question_units.py::test_get_option_count_help_text_branches[Base help-1-3-Base help Please select between 1 and 3 options.]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
