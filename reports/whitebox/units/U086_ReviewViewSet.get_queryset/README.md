# U086 · `ReviewViewSet.get_queryset`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/api/views/review.py`](../../../../src/pretalx/api/views/review.py) dòng 109–161 |
| Độ phức tạp Radon (CC) | 11 |
| CFG | N = 15 nút, E = 20 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 20 − 15 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 3 |
| File test | [`test_U086_ReviewViewSet_get_queryset.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U086_ReviewViewSet_get_queryset.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
109      def get_queryset(self):
110          if not self.event or self.request.user.is_anonymous:
111              # This happens only during API doc generation
112              return Review.objects.none()
113  
114          queryset = (
115              Review.objects.filter(
116                  submission__event=self.request.event,
117                  submission__in=self.visible_submissions,
118              )
119              .select_related("submission", "submission__event", "user")
120              .with_scores()
121              .prefetch_related(
122                  Prefetch(
123                      "answers",
124                      queryset=Answer.objects.select_related(
125                          "submission", "speaker"
126                      ).prefetch_related("options"),
127                  )
128              )
129              .order_by("pk")
130          )
131          expand = self.request.query_params.get("expand", "")
132          if any(field.strip().startswith("submission") for field in expand.split(",")):
133              queryset = queryset.select_related(
134                  "submission__submission_type", "submission__track"
135              ).prefetch_related("submission__resources")
136          if self.check_expanded_fields("scores.category"):
137              queryset = queryset.prefetch_related("scores__category__limit_tracks")
138          if self.check_expanded_fields("submission.speakers"):
139              queryset = queryset.prefetch_related(
140                  Prefetch(
141                      "submission__speakers__submissions",
142                      queryset=self.visible_submissions,
143                  )
144              )
145          if fields := self.check_expanded_fields(
146              "submission.track", "submission.submission_type", "user"
147          ):
148              queryset = queryset.select_related(
149                  *[field.replace(".", "__") for field in fields]
150              )
151          if fields := self.check_expanded_fields(
152              "submission.tags", "submission.assigned_reviewers", "submission.speakers"
153          ):
154              expanded_paths = {"submission.speakers": "submission__speakers__user"}
155              queryset = queryset.prefetch_related(
156                  *[
157                      expanded_paths.get(field, field.replace(".", "__"))
158                      for field in fields
159                  ]
160              )
161          return queryset
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L110: if not self.event or self.request.user.is_anonymous"}
  B2["L112: return Review.objects.none()"]
  B3{"L114–132: if any((field.strip().startswith('submission') for field in…"}
  B4["L133: queryset = queryset.select_related("]
  B5{"L136: if self.check_expanded_fields('scores.category')"}
  B6["L137: queryset = queryset.prefetch_related(#quot;scores__category__lim…"]
  B7{"L138: if self.check_expanded_fields('submission.speakers')"}
  B8["L139: queryset = queryset.prefetch_related("]
  B9{"L145: if (fields := self.check_expanded_fields('submission.track'…"}
  B10["L148: queryset = queryset.select_related("]
  B11{"L151: if (fields := self.check_expanded_fields('submission.tags',…"}
  B12["L154–155: expanded_paths = {#quot;submi… … queryset = queryset.prefetch_…"]
  B13["L161: return queryset"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> EXIT
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B5
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B7
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B9
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B11
  B11 -- Đúng --> B12
  B11 -- Sai --> B13
  B12 --> B13
  B13 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L110→L112 (Đúng) | U086-WB-03 |
| 2 | L110→L114 (Sai) | U086-WB-02, U086-WB-01 |
| 3 | L132→L133 (Đúng) | U086-WB-01 |
| 4 | L132→L136 (Sai) | U086-WB-02 |
| 5 | L136→L137 (Đúng) | U086-WB-01 |
| 6 | L136→L138 (Sai) | U086-WB-02 |
| 7 | L138→L139 (Đúng) | U086-WB-01 |
| 8 | L138→L145 (Sai) | U086-WB-02 |
| 9 | L145→L148 (Đúng) | U086-WB-01 |
| 10 | L145→L151 (Sai) | U086-WB-02 |
| 11 | L151→L154 (Đúng) | U086-WB-01 |
| 12 | L151→L161 (Sai) | U086-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U086-WB-01 | Kịch bản dựng trong test: review get queryset with all expands | assert result is query; assert ("submission__submission_type", "submission__track") in query.select_related_calls; assert ("submission__track", "submission__submission_type", "user") in query.select_related_calls; … (+4 assert) | L110→L114 (Sai); L132→L133 (Đúng); L136→L137 (Đúng); L138→L139 (Đúng); L145→L148 (Đúng); L151→L154 (Đúng) | Pass |
| U086-WB-02 | Kịch bản dựng trong test: review get queryset without expands | assert result is query; assert query.with_scores_called is True; assert query.order_by_args == ("pk",); … (+2 assert) | L110→L114 (Sai); L132→L136 (Sai); L136→L138 (Sai); L138→L145 (Sai); L145→L151 (Sai); L151→L161 (Sai) | Pass |
| U086-WB-03 | event=False; is_anonymous=False | assert result is query; assert query.none_called is True; assert query.filter_kwargs is None | L110→L112 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U086-WB-01: `Unit/bo_test_c2/test_U086_ReviewViewSet_get_queryset.py::test_review_get_queryset_with_all_expands`
- U086-WB-02: `Unit/bo_test_c2/test_U086_ReviewViewSet_get_queryset.py::test_review_get_queryset_without_expands`
- U086-WB-03: `Unit/bo_test_c2/test_U086_ReviewViewSet_get_queryset.py::test_review_get_queryset_returns_none_without_event_or_for_anonymous[False-False]`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
