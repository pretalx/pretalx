# U123 · `QuestionAnswerFilter.filter`

**Đã phủ đủ C2: 8/8 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/interfaces/filters.py`](../../../../src/pretalx/submission/interfaces/filters.py) dòng 120–136 |
| Độ phức tạp Radon (CC) | 9 |
| CFG | N = 12 nút, E = 15 cạnh |
| V(G) = số quyết định + 1 | 4 + 1 = 5 (= E − N + 2 = 15 − 12 + 2) |
| Nhánh C2 | 8/8 |
| Số test case | 3 |
| File test | [`test_U123_QuestionAnswerFilter_filter.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
120      def filter(self, qs, value):
121          sentinels = {entry for entry in value if entry in (ANSWERED, UNANSWERED)}
122          concrete = [entry for entry in value if entry not in sentinels]
123          base = self._answers()
124          query = Q()
125          if concrete:
126              if self.options:
127                  matching = base.filter(options__pk__in=concrete)
128              else:
129                  matching = base.filter(answer__in=concrete)
130              query |= Q(pk__in=self._keys(matching))
131          if ANSWERED in sentinels:
132              answered = base.filter(Q(options__isnull=False) | ~Q(answer=""))
133              query |= Q(pk__in=self._keys(answered))
134          if UNANSWERED in sentinels:
135              query |= ~Q(pk__in=self._keys(base))
136          return qs.filter(query)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L121–125: if concrete"}
  B2{"L126: if self.options"}
  B3["L127: matching = base.filter(options__pk__in=concrete)"]
  B4["L129: matching = base.filter(answer__in=concrete)"]
  B5["L130: query |= Q(pk__in=self._keys(matching))"]
  B6{"L131: if ANSWERED in sentinels"}
  B7["L132–133: answered = base.filter(Q(opti… … query |= Q(pk__in=self._keys(…"]
  B8{"L134: if UNANSWERED in sentinels"}
  B9["L135: query |= ~Q(pk__in=self._keys(base))"]
  B10["L136: return qs.filter(query)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B6
  B2 -- Đúng --> B3
  B2 -- Sai --> B4
  B3 --> B5
  B4 --> B5
  B5 --> B6
  B6 -- Đúng --> B7
  B6 -- Sai --> B8
  B7 --> B8
  B8 -- Đúng --> B9
  B8 -- Sai --> B10
  B9 --> B10
  B10 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L125→L126 (Đúng) | U123-WB-03, U123-WB-01 |
| 2 | L125→L131 (Sai) | U123-WB-02 |
| 3 | L126→L127 (Đúng) | U123-WB-01 |
| 4 | L126→L129 (Sai) | U123-WB-03 |
| 5 | L131→L132 (Đúng) | U123-WB-02 |
| 6 | L131→L134 (Sai) | U123-WB-03, U123-WB-01 |
| 7 | L134→L135 (Đúng) | U123-WB-02 |
| 8 | L134→L136 (Sai) | U123-WB-03, U123-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U123-WB-01 | Kịch bản dựng trong test: question answer filter concrete with options | assert result is qs; assert ("base", "filter", (), {"options__pk__in": ["10", "11"]}) in log; assert len(qs.queries) == 1; … (+1 assert) | L125→L126 (Đúng); L126→L127 (Đúng); L131→L134 (Sai); L134→L136 (Sai) | Pass |
| U123-WB-02 | Kịch bản dựng trong test: question answer filter answered and unanswered sentinels | assert any( entry[0] == "base" and entry[1] == "filter" and len(entry[2]) == 1 and isinstance(entry[2][0], Q) for entry in log ); assert ("base", "filter", (), {"submission__isnull": False}) in log; assert len(qs.queries[0].children) == 2 | L125→L131 (Sai); L131→L132 (Đúng); L134→L135 (Đúng) | Pass |
| U123-WB-03 | Kịch bản dựng trong test: question answer filter concrete without options | assert ("base", "filter", (), {"answer__in": ["yes"]}) in log; assert len(qs.queries[0].children) == 1 | L125→L126 (Đúng); L126→L129 (Sai); L131→L134 (Sai); L134→L136 (Sai) | Pass |

Test tương ứng (pytest node id):

- U123-WB-01: `Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py::test_question_answer_filter_concrete_with_options`
- U123-WB-02: `Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py::test_question_answer_filter_answered_and_unanswered_sentinels`
- U123-WB-03: `Unit/bo_test_c2/test_U123_QuestionAnswerFilter_filter.py::test_question_answer_filter_concrete_without_options`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
