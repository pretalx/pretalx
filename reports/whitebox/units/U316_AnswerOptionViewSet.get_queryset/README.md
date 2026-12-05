# U316 · `AnswerOptionViewSet.get_queryset`

**Đã phủ đủ C2: 2/2 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/question.py`](../../../../src/pretalx/api/views/question.py) dòng 184–194 |
| Độ phức tạp Radon (CC) | 2 |
| CFG | N = 6 nút, E = 6 cạnh |
| V(G) = số quyết định + 1 | 1 + 1 = 2 (= E − N + 2 = 6 − 6 + 2) |
| Nhánh C2 | 2/2 |
| Số test case | 1 |
| File test | [`test_U316_AnswerOptionViewSet_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U316_AnswerOptionViewSet_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
184      def get_queryset(self):
185          questions = questions_for_user(self.event, self.request.user)
186          queryset = AnswerOption.objects.filter(
187              question__in=questions,
188              question__variant__in=[QuestionVariant.CHOICES, QuestionVariant.MULTIPLE],
189          ).select_related("question", "question__event", "question__event__cfp")
190          for field in self.check_expanded_fields(
191              "question.tracks", "question.submission_types"
192          ):
193              queryset = queryset.prefetch_related(field.replace(".", "__"))
194          return queryset
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L185–186: questions = questions_for_use… … queryset = AnswerOption.objec…"]
  B2{"L190: for field in self.check_expanded_fields('question.tracks', …"}
  B3["L193: queryset = queryset.prefetch_related(field.replace(#quot;.#quot;, #quot;__…"]
  B4["L194: return queryset"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B4
  B3 --> B2
  B4 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L190→L193 (lặp) | U316-WB-01 |
| 2 | L190→L194 (thoát vòng lặp) | U316-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U316-WB-01 | expanded=('question.tracks', 'question.submission_types') | expected_prefetches=[('question__tracks',), ('question__submission_types',)] ¦ assert result is query; assert query.filter_kwargs == { "question__in": questions, "question__variant__in": [ QuestionVariant.CHOICES, QuestionVariant.MULTIPLE, ], }; assert query.select_related_args == ( "question", "question__event", "question__event__cfp", ); … (+1 assert) | L190→L193 (lặp); L190→L194 (thoát vòng lặp) | Pass |

Test tương ứng (pytest node id):

- U316-WB-01: `Unit/bo_test_c2/test_U316_AnswerOptionViewSet_get_queryset.py::test_answer_option_get_queryset[expanded1-expected_prefetches1]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
