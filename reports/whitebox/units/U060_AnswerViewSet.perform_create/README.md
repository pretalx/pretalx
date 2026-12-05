# U060 · `AnswerViewSet.perform_create`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/question.py`](../../../../src/pretalx/api/views/question.py) dòng 285–323 |
| Độ phức tạp Radon (CC) | 13 |
| CFG | N = 11 nút, E = 14 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 14 − 11 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 5 |
| File test | [`test_U060_AnswerViewSet_perform_create.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
284      @transaction.atomic()
285      def perform_create(self, serializer):
286          data = serializer.validated_data
287          question = data["question"]
288          submission = data.get("submission")
289          speaker = data.get("speaker")
290          review = data.get("review")
291          target = submission or speaker or review
292  
293          options = data.get("options") or []
294          match question.variant:
295              case QuestionVariant.CHOICES:
296                  value = options[0] if options else None
297              case QuestionVariant.MULTIPLE:
298                  value = options
299              case QuestionVariant.FILE:
300                  value = data.get("answer_file") or data.get("answer")
301              case _:
302                  value = data.get("answer")
303  
304          existing = question.answers.filter(
305              submission=submission, speaker=speaker, review=review
306          ).first()
307          old_value = existing.answer_string if existing else None
308  
309          answer = save_answer(
310              question=question, value=value, target_object=target, existing=existing
311          )
312          serializer.instance = answer
313  
314          new_value = answer.answer_string
315          if existing is None or old_value != new_value:
316              key = f"question-{question.pk}"
317              answer.log_parent.log_action(
318                  ".update",
319                  person=self.request.user,
320                  orga=True,
321                  old_data={key: old_value} if old_value else None,
322                  new_data={key: new_value},
323              )
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L286–295: case QuestionVariant.CHOICES"}
  B2["L296: value = options[0] if options else None"]
  B3{"L297: case QuestionVariant.MULTIPLE"}
  B4["L298: value = options"]
  B5{"L299: case QuestionVariant.FILE"}
  B6["L300: value = data.get(#quot;answer_file#quot;) or data.get(#quot;answer#quot;)"]
  B7["L301–302: case _: … value = data.get(#quot;answer…"]
  B8{"L304–315: if existing is None or old_value != new_value"}
  B9["L316–317: key = f#quot;question-{questi… … answer.log_parent.log_action("]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- khớp --> B2
  B1 -- không khớp --> B3
  B2 --> B8
  B3 -- khớp --> B4
  B3 -- không khớp --> B5
  B4 --> B8
  B5 -- khớp --> B6
  B5 -- không khớp --> B7
  B6 --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> EXIT
  B9 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L295→L296 (khớp) | U060-WB-03 |
| 2 | L295→L297 (không khớp) | U060-WB-05, U060-WB-04, U060-WB-01, U060-WB-02 |
| 3 | L297→L298 (khớp) | U060-WB-05 |
| 4 | L297→L299 (không khớp) | U060-WB-04, U060-WB-01, U060-WB-02 |
| 5 | L299→L300 (khớp) | U060-WB-04 |
| 6 | L299→L301 (không khớp) | U060-WB-01, U060-WB-02 |
| 7 | L315→L316 (Đúng) | U060-WB-03, U060-WB-05, U060-WB-04, U060-WB-01 |
| 8 | L315→thoát hàm (Sai) | U060-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U060-WB-01 | old_answer='old-str'; new_answer='new-str'; should_log=True | assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": {"question-5": old_answer}, "new_data": {"question-5": new_answer}, }, ) ]; assert log_calls == [] | L295→L297 (không khớp); L297→L299 (không khớp); L299→L301 (không khớp); L315→L316 (Đúng) | Pass |
| U060-WB-02 | old_answer='same-str'; new_answer='same-str'; should_log=False | assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": {"question-5": old_answer}, "new_data": {"question-5": new_answer}, }, ) ]; assert log_calls == [] | L295→L297 (không khớp); L297→L299 (không khớp); L299→L301 (không khớp); L315→thoát hàm (Sai) | Pass |
| U060-WB-03 | variant=QuestionVariant.CHOICES; data_extra={'options': ['opt-1']} | expected_value='opt-1' ¦ assert saved_calls == [(question, expected_value, submission, None)]; assert serializer.instance.answer_string == "new-str"; assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": None, "new_data": {"question-42": "new-str"}, }, ) ] | L295→L296 (khớp); L315→L316 (Đúng) | Pass |
| U060-WB-04 | variant=QuestionVariant.FILE; data_extra={'answer_file': 'file-obj', 'answer': 'ignored'} | expected_value='file-obj' ¦ assert saved_calls == [(question, expected_value, submission, None)]; assert serializer.instance.answer_string == "new-str"; assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": None, "new_data": {"question-42": "new-str"}, }, ) ] | L295→L297 (không khớp); L297→L299 (không khớp); L299→L300 (khớp); L315→L316 (Đúng) | Pass |
| U060-WB-05 | variant=QuestionVariant.MULTIPLE; data_extra={'options': ['opt-1', 'opt-2']} | expected_value=['opt-1', 'opt-2'] ¦ assert saved_calls == [(question, expected_value, submission, None)]; assert serializer.instance.answer_string == "new-str"; assert log_calls == [ ( ".update", { "person": user, "orga": True, "old_data": None, "new_data": {"question-42": "new-str"}, }, ) ] | L295→L297 (không khớp); L297→L298 (khớp); L315→L316 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U060-WB-01: `Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_existing_answer_logging[old-str-new-str-True]`
- U060-WB-02: `Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_existing_answer_logging[same-str-same-str-False]`
- U060-WB-03: `Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_variants_and_new_answer_logging[choices-data_extra0-opt-1]`
- U060-WB-04: `Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_variants_and_new_answer_logging[file-data_extra3-file-obj]`
- U060-WB-05: `Unit/bo_test_c2/test_U060_AnswerViewSet_perform_create.py::test_answer_perform_create_variants_and_new_answer_logging[multiple_choice-data_extra2-expected_value2]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
