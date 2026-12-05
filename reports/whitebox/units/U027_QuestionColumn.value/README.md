# U027 · `QuestionColumn.value`

**Đã phủ đủ C2: 20/20 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/columns.py`](../../../../src/pretalx/common/tables/columns.py) dòng 527–557 |
| Độ phức tạp Radon (CC) | 18 |
| CFG | N = 25 nút, E = 34 cạnh |
| V(G) = số quyết định + 1 | 10 + 1 = 11 (= E − N + 2 = 34 − 25 + 2) |
| Nhánh C2 | 20/20 |
| Số test case | 1 |
| File test | [`test_common_tables_columns_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_common_tables_columns_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
527      def value(self, record, table, **kwargs):
528          answer = table.get_answer_for_question(record, self.question.id)
529          if not answer:
530              return None
531          variant = answer.question.variant
532          if variant == "multiple_choice":
533              return [str(option.answer) for option in answer.options.all()]
534          if variant == "boolean":
535              return answer.boolean_answer
536          if variant == "file":
537              if not answer.answer_file:
538                  return None
539              return get_base_url(table.event) + answer.answer_file.url
540          if variant in ("date", "datetime"):
541              try:
542                  value = dt.datetime.fromisoformat(str(answer.answer))
543              except ValueError:
544                  return answer.answer_string or None
545              if variant == "date":
546                  return value.date()
547              if dj_timezone.is_naive(value):
548                  value = value.replace(tzinfo=table.event.tz)
549              return value
550          if variant == "number":
551              try:
552                  number = Decimal(answer.answer)
553              except InvalidOperation:
554                  number = None
555              if number is not None and number.is_finite() and math.isfinite(number):
556                  return number
557          return answer.answer_string or None
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L528–529: if not answer"}
  B2["L530: return None"]
  B3{"L531–532: if variant == 'multiple_choice'"}
  B4["L533: return [str(option.answer) for option in answer.options.all…"]
  B5{"L534: if variant == 'boolean'"}
  B6["L535: return answer.boolean_answer"]
  B7{"L536: if variant == 'file'"}
  B8{"L537: if not answer.answer_file"}
  B9["L538: return None"]
  B10["L539: return get_base_url(table.event) + answer.answer_file.url"]
  B11{"L540: if variant in ('date', 'datetime')"}
  B12{"L541–545: if variant == 'date'"}
  B13["L543–544: except ValueError: … return answer.answer_string o…"]
  B14["L546: return value.date()"]
  B15{"L547: if dj_timezone.is_naive(value)"}
  B16["L548: value = value.replace(tzinfo=table.event.tz)"]
  B17["L549: return value"]
  B18{"L550: if variant == 'number'"}
  B19["L551–552: try: … number = Decimal(answer.answe…"]
  B20["L553–554: except InvalidOperation: … number = None"]
  B21{"L555: if number is not None and number.is_finite() and math.isfin…"}
  B22["L556: return number"]
  B23["L557: return answer.answer_string or None"]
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
  B7 -- Sai --> B11
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> EXIT
  B10 --> EXIT
  B11 -- Đúng --> B12
  B11 -- Sai --> B18
  B12 -- Đúng --> B14
  B12 -- Sai --> B15
  B13 --> EXIT
  B14 --> EXIT
  B15 -- Đúng --> B16
  B15 -- Sai --> B17
  B16 --> B17
  B17 --> EXIT
  B18 -- Đúng --> B19
  B18 -- Sai --> B23
  B19 --> B21
  B20 --> B21
  B21 -- Đúng --> B22
  B21 -- Sai --> B23
  B22 --> EXIT
  B23 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L529→L530 (Đúng) | U027-WB-01 |
| 2 | L529→L531 (Sai) | U027-WB-01 |
| 3 | L532→L533 (Đúng) | U027-WB-01 |
| 4 | L532→L534 (Sai) | U027-WB-01 |
| 5 | L534→L535 (Đúng) | U027-WB-01 |
| 6 | L534→L536 (Sai) | U027-WB-01 |
| 7 | L536→L537 (Đúng) | U027-WB-01 |
| 8 | L536→L540 (Sai) | U027-WB-01 |
| 9 | L537→L538 (Đúng) | U027-WB-01 |
| 10 | L537→L539 (Sai) | U027-WB-01 |
| 11 | L540→L541 (Đúng) | U027-WB-01 |
| 12 | L540→L550 (Sai) | U027-WB-01 |
| 13 | L545→L546 (Đúng) | U027-WB-01 |
| 14 | L545→L547 (Sai) | U027-WB-01 |
| 15 | L547→L548 (Đúng) | U027-WB-01 |
| 16 | L547→L549 (Sai) | U027-WB-01 |
| 17 | L550→L551 (Đúng) | U027-WB-01 |
| 18 | L550→L557 (Sai) | U027-WB-01 |
| 19 | L555→L556 (Đúng) | U027-WB-01 |
| 20 | L555→L557 (Sai) | U027-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U027-WB-01 | Kịch bản dựng trong test: question column value variants | assert eval_answer(None) is None; assert eval_answer(mc_answer) == ["A", "B"]; assert eval_answer(bool_answer) is True; … (+10 assert) | L529→L530 (Đúng); L529→L531 (Sai); L532→L533 (Đúng); L532→L534 (Sai); L534→L535 (Đúng); L534→L536 (Sai); L536→L537 (Đúng); L536→L540 (Sai); L537→L538 (Đúng); L537→L539 (Sai); L540→L541 (Đúng); L540→L550 (Sai); L545→L546 (Đúng); L545→L547 (Sai); L547→L548 (Đúng); L547→L549 (Sai); L550→L551 (Đúng); L550→L557 (Sai); L555→L556 (Đúng); L555→L557 (Sai) | Pass |

Test tương ứng (pytest node id):

- U027-WB-01: `Unit/whitebox/test_common_tables_columns_units.py::test_question_column_value_variants`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
