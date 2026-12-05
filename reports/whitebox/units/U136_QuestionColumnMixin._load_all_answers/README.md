# U136 · `QuestionColumnMixin._load_all_answers`

**Đã phủ đủ C2: 4/4 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/common/tables/table.py`](../../../../src/pretalx/common/tables/table.py) dòng 77–105 |
| Độ phức tạp Radon (CC) | 8 |
| CFG | N = 7 nút, E = 8 cạnh |
| V(G) = số quyết định + 1 | 2 + 1 = 3 (= E − N + 2 = 8 − 7 + 2) |
| Nhánh C2 | 4/4 |
| Số test case | 2 |
| File test | [`test_U136_QuestionColumnMixin__load_all_answers.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U136_QuestionColumnMixin__load_all_answers.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
 77      def _load_all_answers(self):
 78          try:
 79              record_ids = [row.record.pk for row in self.rows]
 80          except (
 81              AttributeError,
 82              TypeError,
 83          ):  # pragma: no cover -- defensive fallback for partially-initialised tables
 84              record_ids = [record.pk for record in self.data]
 85  
 86          if not record_ids:
 87              self._answers_cache = {}
 88              return
 89  
 90          questions = [
 91              column.column.question
 92              for column in self.columns
 93              if isinstance(column.column, QuestionColumn)
 94          ]
 95          filter_field = self._get_answer_filter_field()
 96          answers = (
 97              Answer.objects.filter(**{filter_field: record_ids}, question__in=questions)
 98              .select_related("question")
 99              .prefetch_related("options")
100          )
101          self._answers_cache = {}
102          cache_key = f"{self._question_model}_id"
103          for answer in answers:
104              answer_key = getattr(answer, cache_key, None)
105              self._answers_cache.setdefault(answer_key, {})[answer.question_id] = answer
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L78–86: if not record_ids"}
  B2["L87–88: self._answers_cache = {} … return"]
  B3["L90–102: questions = [ … cache_key = f#quot;{self._que…"]
  B4{"L103: for answer in answers"}
  B5["L104–105: answer_key = getattr(answer, … … self._answers_cache.setdefaul…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 --> B4
  B4 -- lặp --> B5
  B4 -- thoát vòng lặp --> EXIT
  B5 --> B4
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L86→L87 (Đúng) | U136-WB-02 |
| 2 | L86→L90 (Sai) | U136-WB-01 |
| 3 | L103→L104 (lặp) | U136-WB-01 |
| 4 | L103→thoát hàm (thoát vòng lặp) | U136-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U136-WB-01 | Kịch bản dựng trong test: question column mixin load all answers populates and handles zero answers | assert table._answers_cache == {}; assert captured_filters[-1]["submission_id__in"] == [1, 2]; assert captured_filters[-1]["question__in"] == [q1]; … (+1 assert) | L86→L90 (Sai); L103→L104 (lặp); L103→thoát hàm (thoát vòng lặp) | Pass |
| U136-WB-02 | Kịch bản dựng trong test: question column mixin load all answers empty records | assert table._answers_cache == {} | L86→L87 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U136-WB-01: `Unit/bo_test_c2/test_U136_QuestionColumnMixin__load_all_answers.py::test_question_column_mixin_load_all_answers_populates_and_handles_zero_answers`
- U136-WB-02: `Unit/bo_test_c2/test_U136_QuestionColumnMixin__load_all_answers.py::test_question_column_mixin_load_all_answers_empty_records`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
