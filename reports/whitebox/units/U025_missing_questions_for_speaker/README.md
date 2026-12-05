# U025 · `missing_questions_for_speaker`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/queries/question.py`](../../../../src/pretalx/submission/domain/queries/question.py) dòng 137–182 |
| Độ phức tạp Radon (CC) | 19 |
| CFG | N = 16 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 23 − 16 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 2 |
| File test | [`test_submission_domain_queries_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_queries_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
137  def missing_questions_for_speaker(*, speaker, submissions, questions):
138      """Questions a speaker hasn't fully answered for submissions."""
139      speaker_submissions = list(submissions.filter(speakers=speaker))
140      submission_questions = [
141          q for q in questions if q.target == QuestionTarget.SUBMISSION
142      ]
143      speaker_questions = [
144          q
145          for q in questions
146          if q.target == QuestionTarget.SPEAKER
147          and question_applies_to_any_submission(q, speaker_submissions)
148      ]
149  
150      missing = []
151      if submission_questions and speaker_submissions:
152          answers_by_pair = {
153              (a.question_id, a.submission_id): a
154              for a in Answer.objects.filter(
155                  question__in=submission_questions, submission__in=speaker_submissions
156              )
157              .select_related("question")
158              .prefetch_related("options")
159          }
160          for question in submission_questions:
161              for submission in speaker_submissions:
162                  if not question_applies_to_submission(question, submission):
163                      continue
164                  answer = answers_by_pair.get((question.pk, submission.pk))
165                  if not answer or not answer.is_answered:
166                      missing.append(question)
167                      break
168  
169      if speaker_questions:
170          answers_by_question = {
171              a.question_id: a
172              for a in Answer.objects.filter(
173                  question__in=speaker_questions, speaker=speaker
174              )
175              .select_related("question")
176              .prefetch_related("options")
177          }
178          for question in speaker_questions:
179              answer = answers_by_question.get(question.pk)
180              if not answer or not answer.is_answered:
181                  missing.append(question)
182      return missing
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L139–151: if submission_questions and speaker_submissions"}
  B2["L152: answers_by_pair = {"]
  B3{"L160: for question in submission_questions"}
  B4{"L161: for submission in speaker_submissions"}
  B5{"L162: if not question_applies_to_submission(question, submission)"}
  B6["L163: continue"]
  B7{"L164–165: if not answer or not answer.is_answered"}
  B8["L166–167: missing.append(question) … break"]
  B9{"L169: if speaker_questions"}
  B10["L170: answers_by_question = {"]
  B11{"L178: for question in speaker_questions"}
  B12{"L179–180: if not answer or not answer.is_answered"}
  B13["L181: missing.append(question)"]
  B14["L182: return missing"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B9
  B2 --> B3
  B3 -- lặp --> B4
  B3 -- thoát vòng lặp --> B9
  B4 -- thoát vòng lặp --> B3
  B4 -- lặp --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B4
  B7 -- Sai --> B4
  B7 -- Đúng --> B8
  B8 --> B3
  B9 -- Đúng --> B10
  B9 -- Sai --> B14
  B10 --> B11
  B11 -- lặp --> B12
  B11 -- thoát vòng lặp --> B14
  B12 -- Sai --> B11
  B12 -- Đúng --> B13
  B13 --> B11
  B14 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L151→L152 (Đúng) | U025-WB-01 |
| 2 | L151→L169 (Sai) | U025-WB-02 |
| 3 | L160→L161 (lặp) | U025-WB-01 |
| 4 | L160→L169 (thoát vòng lặp) | U025-WB-01 |
| 5 | L161→L160 (thoát vòng lặp) | U025-WB-01 |
| 6 | L161→L162 (lặp) | U025-WB-01 |
| 7 | L162→L163 (Đúng) | U025-WB-01 |
| 8 | L162→L164 (Sai) | U025-WB-01 |
| 9 | L165→L161 (Sai) | U025-WB-01 |
| 10 | L165→L166 (Đúng) | U025-WB-01 |
| 11 | L169→L170 (Đúng) | U025-WB-01 |
| 12 | L169→L182 (Sai) | U025-WB-02 |
| 13 | L178→L179 (lặp) | U025-WB-01 |
| 14 | L178→L182 (thoát vòng lặp) | U025-WB-01 |
| 15 | L180→L178 (Sai) | U025-WB-01 |
| 16 | L180→L181 (Đúng) | U025-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U025-WB-01 | Kịch bản dựng trong test: covers submission and speaker questions | assert result == [q_sub_missing, q_spk_missing] | L151→L152 (Đúng); L160→L161 (lặp); L160→L169 (thoát vòng lặp); L161→L160 (thoát vòng lặp); L161→L162 (lặp); L162→L163 (Đúng); L162→L164 (Sai); L165→L161 (Sai); L165→L166 (Đúng); L169→L170 (Đúng); L178→L179 (lặp); L178→L182 (thoát vòng lặp); L180→L178 (Sai); L180→L181 (Đúng) | Pass |
| U025-WB-02 | Kịch bản dựng trong test: handles empty submissions and questions | assert result == [] | L151→L169 (Sai); L169→L182 (Sai) | Pass |

Test tương ứng (pytest node id):

- U025-WB-01: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_missing_questions_for_speaker_covers_submission_and_speaker_questions`
- U025-WB-02: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_missing_questions_for_speaker_handles_empty_submissions_and_questions`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
