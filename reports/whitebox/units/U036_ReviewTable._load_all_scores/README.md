# U036 · `ReviewTable._load_all_scores`

**Đã phủ đủ C2: 16/16 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/submission.py`](../../../../src/pretalx/orga/tables/submission.py) dòng 770–817 |
| Độ phức tạp Radon (CC) | 17 |
| CFG | N = 16 nút, E = 23 cạnh |
| V(G) = số quyết định + 1 | 8 + 1 = 9 (= E − N + 2 = 23 − 16 + 2) |
| Nhánh C2 | 16/16 |
| Số test case | 3 |
| File test | [`test_U036_ReviewTable__load_all_scores.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U036_ReviewTable__load_all_scores.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
770      def _load_all_scores(self):
771          try:
772              submission_ids = [row.record.pk for row in self.rows]
773          except (
774              AttributeError,
775              TypeError,
776          ):  # pragma: no cover -- defensive fallback for partially-initialised tables
777              submission_ids = [submission.pk for submission in self.data]
778  
779          if not submission_ids:
780              self._scores_cache = {}
781              return
782  
783          independent_ids = [cat.pk for cat in self.independent_categories]
784          reviews = Review.objects.filter(
785              submission_id__in=submission_ids
786          ).prefetch_related("scores")
787  
788          # Build cache: {submission_id: {category_id: score}}
789          self._scores_cache = {}
790  
791          if self.can_see_all_reviews:
792              mapping = defaultdict(lambda: defaultdict(list))
793              for review in reviews:
794                  for score in review.scores.all():
795                      if score.category_id in independent_ids:
796                          mapping[review.submission_id][score.category_id].append(
797                              score.value
798                          )
799  
800              aggregate = (
801                  statistics.median
802                  if self.aggregate_method == "median"
803                  else statistics.fmean
804              )
805              for submission_id, categories in mapping.items():
806                  self._scores_cache[submission_id] = {
807                      cat_id: round(aggregate(values), 1)
808                      for cat_id, values in categories.items()
809                  }
810          else:
811              for review in reviews:
812                  if review.user_id == self.request_user.pk:
813                      self._scores_cache[review.submission_id] = {
814                          score.category_id: score.value
815                          for score in review.scores.all()
816                          if score.category_id in independent_ids
817                      }
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L771–779: if not submission_ids"}
  B2["L780–781: self._scores_cache = {} … return"]
  B3{"L783–791: if self.can_see_all_reviews"}
  B4["L792: mapping = defaultdict(lambda: defaultdict(list))"]
  B5{"L793: for review in reviews"}
  B6{"L794: for score in review.scores.all()"}
  B7{"L795: if score.category_id in independent_ids"}
  B8["L796: mapping[review.submission_id][score.category_id].append("]
  B9["L800: aggregate = ("]
  B10{"L805: for (submission_id, categories) in mapping.items()"}
  B11["L806: self._scores_cache[submission_id] = {"]
  B12{"L811: for review in reviews"}
  B13{"L812: if review.user_id == self.request_user.pk"}
  B14["L813: self._scores_cache[review.submission_id] = {"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B12
  B4 --> B5
  B5 -- lặp --> B6
  B5 -- thoát vòng lặp --> B9
  B6 -- thoát vòng lặp --> B5
  B6 -- lặp --> B7
  B7 -- Sai --> B6
  B7 -- Đúng --> B8
  B8 --> B6
  B9 --> B10
  B10 -- lặp --> B11
  B10 -- thoát vòng lặp --> EXIT
  B11 --> B10
  B12 -- lặp --> B13
  B12 -- thoát vòng lặp --> EXIT
  B13 -- Sai --> B12
  B13 -- Đúng --> B14
  B14 --> B12
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L779→L780 (Đúng) | U036-WB-03 |
| 2 | L779→L783 (Sai) | U036-WB-01, U036-WB-02 |
| 3 | L791→L792 (Đúng) | U036-WB-01 |
| 4 | L791→L811 (Sai) | U036-WB-02 |
| 5 | L793→L794 (lặp) | U036-WB-01 |
| 6 | L793→L800 (thoát vòng lặp) | U036-WB-01 |
| 7 | L794→L793 (thoát vòng lặp) | U036-WB-01 |
| 8 | L794→L795 (lặp) | U036-WB-01 |
| 9 | L795→L794 (Sai) | U036-WB-01 |
| 10 | L795→L796 (Đúng) | U036-WB-01 |
| 11 | L805→L806 (lặp) | U036-WB-01 |
| 12 | L805→thoát hàm (thoát vòng lặp) | U036-WB-01 |
| 13 | L811→L812 (lặp) | U036-WB-02 |
| 14 | L811→thoát hàm (thoát vòng lặp) | U036-WB-02 |
| 15 | L812→L811 (Sai) | U036-WB-02 |
| 16 | L812→L813 (Đúng) | U036-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U036-WB-01 | aggregate_method='mean' | expected_score=3.0 ¦ assert table._scores_cache == {1: {10: expected_score}} | L779→L783 (Sai); L791→L792 (Đúng); L793→L794 (lặp); L793→L800 (thoát vòng lặp); L794→L793 (thoát vòng lặp); L794→L795 (lặp); L795→L794 (Sai); L795→L796 (Đúng); L805→L806 (lặp); L805→thoát hàm (thoát vòng lặp) | Pass |
| U036-WB-02 | Kịch bản dựng trong test: review table load all scores only own reviews | assert table._scores_cache == {1: {10: 4}} | L779→L783 (Sai); L791→L811 (Sai); L811→L812 (lặp); L811→thoát hàm (thoát vòng lặp); L812→L811 (Sai); L812→L813 (Đúng) | Pass |
| U036-WB-03 | Kịch bản dựng trong test: review table load all scores empty rows | assert table._scores_cache == {} | L779→L780 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U036-WB-01: `Unit/bo_test_c2/test_U036_ReviewTable__load_all_scores.py::test_review_table_load_all_scores_can_see_all_reviews[mean-3.0]`
- U036-WB-02: `Unit/bo_test_c2/test_U036_ReviewTable__load_all_scores.py::test_review_table_load_all_scores_only_own_reviews`
- U036-WB-03: `Unit/bo_test_c2/test_U036_ReviewTable__load_all_scores.py::test_review_table_load_all_scores_empty_rows`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
