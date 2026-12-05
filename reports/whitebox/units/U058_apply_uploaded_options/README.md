# U058 · `apply_uploaded_options`

**Đã phủ đủ C2: 18/18 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/question.py`](../../../../src/pretalx/submission/domain/question.py) dòng 42–90 |
| Độ phức tạp Radon (CC) | 14 |
| CFG | N = 24 nút, E = 31 cạnh |
| V(G) = số quyết định + 1 | 9 + 1 = 10 (đồ thị có P = 2 thành phần rời: E − N + 2P = 11) |
| Nhánh C2 | 18/18 |
| Số test case | 4 |
| File test | [`test_submission_domain_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
42  def apply_uploaded_options(*, question, options, replace):
43      from i18nfield.strings import LazyI18nString, override  # noqa: PLC0415 -- slow import
44  
45      if not options:
46          return
47  
48      if replace:
49          with transaction.atomic():
50              question.answers.all().delete()
51              question.options.all().delete()
52              for index, option in enumerate(options):
53                  question.options.create(answer=option, position=index + 1)
54          return
55  
56      existing_options = question.options.all()
57      use_i18n = isinstance(options[0], LazyI18nString) and question.event.is_multilingual
58      if use_i18n:
59          existing_by_key = {str(opt.answer): opt for opt in existing_options}
60      else:
61          # Monolingual i18n strings with strings aren't equal, so we normalise.
62          with override(question.event.locale):
63              existing_by_key = {str(opt.answer): opt for opt in existing_options}
64              options = [str(opt) for opt in options]
65  
66      new_option_data = []
67      changed_options = []
68      for index, option in enumerate(options):
69          key = str(option)
70          if key not in existing_by_key:
71              new_option_data.append((option, index + 1))
72          else:
73              existing_option = existing_by_key[key]
74              if existing_option.position != index + 1:
75                  existing_option.position = index + 1
76                  changed_options.append(existing_option)
77  
78      new_options = []
79      if new_option_data:
80          codes = AnswerOption.generate_unique_codes(
81              len(new_option_data), question=question
82          )
83          for (option, position), code in zip(new_option_data, codes, strict=False):
84              new_options.append(
85                  AnswerOption(
86                      question=question, answer=option, position=position, identifier=code
87                  )
88              )
89      AnswerOption.objects.bulk_create(new_options)
90      AnswerOption.objects.bulk_update(changed_options, ["position"])
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L43: from i18nfield.strings import LazyI18nString, override # no…"]
  B2{"L45: if not options"}
  B3["L46: return"]
  B4{"L48: if replace"}
  B5["L49–51: with transaction.atomic(): … question.options.all().delete…"]
  B6{"L52: for (index, option) in enumerate(options)"}
  B7["L53: question.options.create(answer=option, position=index + 1)"]
  B8["L54: return"]
  B9{"L56–58: if use_i18n"}
  B10["L59: existing_by_key = {str(opt.answer): opt for opt in existing…"]
  B11["L62–64: with override(question.event.… … options = [str(opt) for opt i…"]
  B12["L66–67: new_option_data = [] … changed_options = []"]
  B13{"L68: for (index, option) in enumerate(options)"}
  B14{"L69–70: if key not in existing_by_key"}
  B15["L71: new_option_data.append((option, index + 1))"]
  B16{"L73–74: if existing_option.position != index + 1"}
  B17["L75–76: existing_option.position = in… … changed_options.append(existi…"]
  B18{"L78–79: if new_option_data"}
  B19["L80: codes = AnswerOption.generate_unique_codes("]
  B20{"L83: for ((option, position), code) in zip(new_option_data, code…"}
  B21["L84: new_options.append("]
  B22["L89–90: AnswerOption.objects.bulk_cre… … AnswerOption.objects.bulk_upd…"]
  EXIT(["Kết thúc"])
  START --> B1
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> EXIT
  B4 -- Đúng --> B5
  B4 -- Sai --> B9
  B5 --> B6
  B6 -- lặp --> B7
  B6 -- thoát vòng lặp --> B8
  B7 --> B6
  B8 --> EXIT
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B12
  B11 --> B12
  B12 --> B13
  B13 -- lặp --> B14
  B13 -- thoát vòng lặp --> B18
  B14 -- Đúng --> B15
  B14 -- Sai --> B16
  B15 --> B13
  B16 -- Sai --> B13
  B16 -- Đúng --> B17
  B17 --> B13
  B18 -- Đúng --> B19
  B18 -- Sai --> B22
  B19 --> B20
  B20 -- lặp --> B21
  B20 -- thoát vòng lặp --> B22
  B21 --> B20
  B22 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L45→L46 (Đúng) | U058-WB-04 |
| 2 | L45→L48 (Sai) | U058-WB-01, U058-WB-02, U058-WB-03 |
| 3 | L48→L49 (Đúng) | U058-WB-02 |
| 4 | L48→L56 (Sai) | U058-WB-01, U058-WB-03 |
| 5 | L52→L53 (lặp) | U058-WB-02 |
| 6 | L52→L54 (thoát vòng lặp) | U058-WB-02 |
| 7 | L58→L59 (Đúng) | U058-WB-01 |
| 8 | L58→L62 (Sai) | U058-WB-03 |
| 9 | L68→L69 (lặp) | U058-WB-01, U058-WB-03 |
| 10 | L68→L78 (thoát vòng lặp) | U058-WB-01, U058-WB-03 |
| 11 | L70→L71 (Đúng) | U058-WB-01 |
| 12 | L70→L73 (Sai) | U058-WB-01, U058-WB-03 |
| 13 | L74→L68 (Sai) | U058-WB-01, U058-WB-03 |
| 14 | L74→L75 (Đúng) | U058-WB-01 |
| 15 | L79→L80 (Đúng) | U058-WB-01 |
| 16 | L79→L89 (Sai) | U058-WB-03 |
| 17 | L83→L84 (lặp) | U058-WB-01 |
| 18 | L83→L89 (thoát vòng lặp) | U058-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U058-WB-01 | Kịch bản dựng trong test: merges multilingual i18n options | assert existing_same.position == 1; assert existing_moved.position == 2; assert len(created) == 1; … (+3 assert) | L45→L48 (Sai); L48→L56 (Sai); L58→L59 (Đúng); L68→L69 (lặp); L68→L78 (thoát vòng lặp); L70→L71 (Đúng); L70→L73 (Sai); L74→L68 (Sai); L74→L75 (Đúng); L79→L80 (Đúng); L83→L84 (lặp); L83→L89 (thoát vòng lặp) | Pass |
| U058-WB-02 | Kịch bản dựng trong test: replaces answers and options | assert deleted == ["answers", "options"]; assert created == [ {"answer": "Alpha", "position": 1}, {"answer": "Beta", "position": 2}, ] | L45→L48 (Sai); L48→L49 (Đúng); L52→L53 (lặp); L52→L54 (thoát vòng lặp) | Pass |
| U058-WB-03 | Kịch bản dựng trong test: monolingual with only existing options in place | assert created == []; assert updated == [([], ["position"])] | L45→L48 (Sai); L48→L56 (Sai); L58→L62 (Sai); L68→L69 (lặp); L68→L78 (thoát vòng lặp); L70→L73 (Sai); L74→L68 (Sai); L79→L89 (Sai) | Pass |
| U058-WB-04 | Kịch bản dựng trong test: returns early for empty options | assert question_domain.apply_uploaded_options( question=question, options=[], replace=False ) is None | L45→L46 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U058-WB-01: `Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_merges_multilingual_i18n_options`
- U058-WB-02: `Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_replaces_answers_and_options`
- U058-WB-03: `Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_monolingual_with_only_existing_options_in_place`
- U058-WB-04: `Unit/whitebox/test_submission_domain_question_units.py::test_apply_uploaded_options_returns_early_for_empty_options`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
