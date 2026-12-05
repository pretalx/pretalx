# U068 · `Answer.answer_string`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/models/question.py`](../../../../src/pretalx/submission/models/question.py) dòng 533–556 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 20 nút, E = 27 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 27 − 20 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 6 |
| File test | [`test_submission_models_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_models_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
532      @property
533      def answer_string(self):
534          if self.question.variant in ("number", "string", "text", "url"):
535              return self.answer or ""
536          if self.question.variant == "boolean":
537              if self.boolean_answer is True:
538                  return _("Yes")
539              if self.boolean_answer is False:
540                  return _("No")
541              return ""
542          if self.question.variant in ("date", "datetime"):
543              try:
544                  value = dt.datetime.fromisoformat(str(self.answer))
545                  if self.question.variant == "date":
546                      return date_format(value.date(), "SHORT_DATE_FORMAT")
547                  if is_naive(value):
548                      value = value.replace(tzinfo=self.event.tz)
549                  return date_format(
550                      value.astimezone(self.event.tz), "SHORT_DATETIME_FORMAT"
551                  )
552              except (ValueError, OverflowError):
553                  return self.answer
554          if self.question.variant == "file":
555              return self.answer_file.url if self.answer_file else ""
556          return ", ".join(str(option.answer) for option in self.options.all())
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L534: if self.question.variant in ('number', 'string', 'text', 'u…"}
  B2["L535: return self.answer or #quot;#quot;"]
  B3{"L536: if self.question.variant == 'boolean'"}
  B4{"L537: if self.boolean_answer is True"}
  B5["L538: return _(#quot;Yes#quot;)"]
  B6{"L539: if self.boolean_answer is False"}
  B7["L540: return _(#quot;No#quot;)"]
  B8["L541: return #quot;#quot;"]
  B9{"L542: if self.question.variant in ('date', 'datetime')"}
  B10{"L543–545: if self.question.variant == 'date'"}
  B11["L546: return date_format(value.date(), #quot;SHORT_DATE_FORMAT#quot;)"]
  B12{"L547: if is_naive(value)"}
  B13["L548: value = value.replace(tzinfo=self.event.tz)"]
  B14["L549: return date_format("]
  B15["L552–553: except (ValueError, OverflowE… … return self.answer"]
  B16{"L554: if self.question.variant == 'file'"}
  B17["L555: return self.answer_file.url if self.answer_file else #quot;#quot;"]
  B18["L556: return #quot;, #quot;.join(str(option.answer) for option in self.opti…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B9
  B4 -- Đúng --> B5
  B4 -- Sai --> B6
  B5 --> EXIT
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> EXIT
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B16
  B10 -- Đúng --> B11
  B10 -- Sai --> B12
  B11 --> EXIT
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B14
  B14 --> EXIT
  B15 --> EXIT
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B17 --> EXIT
  B18 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L534→L535 (Đúng) | U068-WB-06 |
| 2 | L534→L536 (Sai) | U068-WB-05, U068-WB-02, U068-WB-04, U068-WB-03, U068-WB-01 |
| 3 | L536→L537 (Đúng) | U068-WB-05, U068-WB-02, U068-WB-04 |
| 4 | L536→L542 (Sai) | U068-WB-03, U068-WB-01 |
| 5 | L537→L538 (Đúng) | U068-WB-05 |
| 6 | L537→L539 (Sai) | U068-WB-02, U068-WB-04 |
| 7 | L539→L540 (Đúng) | U068-WB-02 |
| 8 | L539→L541 (Sai) | U068-WB-04 |
| 9 | L542→L543 (Đúng) | U068-WB-01 |
| 10 | L542→L554 (Sai) | U068-WB-03 |
| 11 | L545→L546 (Đúng) | U068-WB-01 |
| 12 | L545→L547 (Sai) | U068-WB-01 |
| 13 | L547→L548 (Đúng) | U068-WB-01 |
| 14 | L547→L549 (Sai) | U068-WB-01 |
| 15 | L554→L555 (Đúng) | U068-WB-03 |
| 16 | L554→L556 (Sai) | U068-WB-03 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U068-WB-01 | Kịch bản dựng trong test: date and datetime variants | assert Answer.answer_string.fget(date_obj); assert Answer.answer_string.fget(naive_dt_obj); assert Answer.answer_string.fget(aware_dt_obj); … (+1 assert) | L534→L536 (Sai); L536→L542 (Sai); L542→L543 (Đúng); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai) | Pass |
| U068-WB-02 | boolean_answer=False | expected='No' ¦ assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L540 (Đúng) | Pass |
| U068-WB-03 | Kịch bản dựng trong test: file and choice variants | assert Answer.answer_string.fget(with_file) == "/media/upload.pdf"; assert Answer.answer_string.fget(without_file) == ""; assert Answer.answer_string.fget(choices) == "Alpha, Beta" | L534→L536 (Sai); L536→L542 (Sai); L542→L554 (Sai); L554→L555 (Đúng); L554→L556 (Sai) | Pass |
| U068-WB-04 | boolean_answer=None | expected='' ¦ assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L539 (Sai); L539→L541 (Sai) | Pass |
| U068-WB-05 | boolean_answer=True | expected='Yes' ¦ assert str(Answer.answer_string.fget(obj)) == expected | L534→L536 (Sai); L536→L537 (Đúng); L537→L538 (Đúng) | Pass |
| U068-WB-06 | variant='number'; answer='42' | expected='42' ¦ assert Answer.answer_string.fget(obj) == expected | L534→L535 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U068-WB-01: `Unit/whitebox/test_submission_models_question_units.py::test_answer_string_date_and_datetime_variants`
- U068-WB-02: `Unit/whitebox/test_submission_models_question_units.py::test_answer_string_boolean_variant[False-No]`
- U068-WB-03: `Unit/whitebox/test_submission_models_question_units.py::test_answer_string_file_and_choice_variants`
- U068-WB-04: `Unit/whitebox/test_submission_models_question_units.py::test_answer_string_boolean_variant[None-]`
- U068-WB-05: `Unit/whitebox/test_submission_models_question_units.py::test_answer_string_boolean_variant[True-Yes]`
- U068-WB-06: `Unit/whitebox/test_submission_models_question_units.py::test_answer_string_text_variants[number-42-42]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
