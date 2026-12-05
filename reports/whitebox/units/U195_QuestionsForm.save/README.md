# U195 · `QuestionsForm.save`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/forms/question.py`](../../../../src/pretalx/submission/interfaces/forms/question.py) dòng 361–389 |
| Độ phức tạp Radon (CC) | 6 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_submission_forms_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_forms_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
361      def save(self, *, submission=None, speaker=None, review=None):
362          """Persist all cleaned answers.
363  
364          ``submission`` / ``speaker`` / ``review`` provide parent objects
365          only known after validation (e.g. creating a new submission). When
366          given, they override the values passed to ``__init__`` for this
367          call only; ``self`` is not mutated.
368          """
369          targets = {
370              QuestionTarget.SUBMISSION: (
371                  submission if submission is not None else self.submission
372              ),
373              QuestionTarget.SPEAKER: (speaker if speaker is not None else self.speaker),
374              QuestionTarget.REVIEWER: (review if review is not None else self.review),
375          }
376          for key, value in self.cleaned_data.items():
377              field = self.fields[key]
378              target_object = targets[field.question.target]
379              if target_object is None:
380                  raise ValueError(
381                      f"Cannot save answer to question {field.question.pk}: "
382                      f"no {field.question.target} target object available."
383                  )
384              field.answer = save_answer(
385                  question=field.question,
386                  value=value,
387                  existing=field.answer,
388                  target_object=target_object,
389              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L369: targets = {"]
  B2{"L376: for (key, value) in self.cleaned_data.items()"}
  B3{"L377–379: if target_object is None"}
  B4["L380: raise ValueError("]
  B5["L384: field.answer = save_answer("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> EXIT
  B5 --> B2
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L376→L377 (lặp) | U195-WB-01, U195-WB-02 |
| 2 | L376→thoát hàm (thoát vòng lặp) | U195-WB-01 |
| 3 | L379→L380 (Đúng) | U195-WB-02 |
| 4 | L379→L384 (Sai) | U195-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U195-WB-01 | Kịch bản dựng trong test: questions form save uses default and override targets | assert saved_calls == [ (1, "v1", "old-1", "override-sub"), (2, "v2", None, "default-spk"), (3, "v3", None, "default-rev"), ]; assert form.fields["q1"].answer == "saved-1"; assert form.fields["q2"].answer == "saved-2" | L376→L377 (lặp); L376→thoát hàm (thoát vòng lặp); L379→L384 (Sai) | Pass |
| U195-WB-02 | Kịch bản dựng trong test: questions form save raises when target missing | ném ValueError | L376→L377 (lặp); L379→L380 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U195-WB-01: `Unit/whitebox/test_submission_forms_question_units.py::test_questions_form_save_uses_default_and_override_targets`
- U195-WB-02: `Unit/whitebox/test_submission_forms_question_units.py::test_questions_form_save_raises_when_target_missing`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
