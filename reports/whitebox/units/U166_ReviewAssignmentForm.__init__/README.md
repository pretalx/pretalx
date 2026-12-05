# U166 · `ReviewAssignmentForm.__init__`

**Đã phủ đủ C2: 6/6 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/forms/review.py`](../../../../src/pretalx/orga/forms/review.py) dòng 36–70 |
| Độ phức tạp Radon (CC) | 7 |
| CFG | N = 9 nút, E = 11 cạnh |
| V(G) = số quyết định + 1 | 3 + 1 = 4 (= E − N + 2 = 11 − 9 + 2) |
| Nhánh C2 | 6/6 |
| Số test case | 1 |
| File test | [`test_U166_ReviewAssignmentForm___init.py`](../../../../kiemthu_tests/Unit/bo_test_c2/test_U166_ReviewAssignmentForm___init.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
36      def __init__(
37          self,
38          *args,
39          event=None,
40          review_mapping=None,
41          submissions=None,
42          reviewers=None,
43          **kwargs,
44      ):
45          self.event = event
46          self.review_mapping = review_mapping or {}
47          self.reviewers = (
48              reviewers
49              if reviewers is not None
50              else self.event.reviewers.order_by("name")
51          ).prefetch_related("assigned_reviews", "teams", "teams__limit_tracks")
52          self.submissions = (
53              (
54                  submissions
55                  if submissions is not None
56                  else self.event.submissions.order_by("title")
57              )
58              .select_related("track")
59              .prefetch_related("assigned_reviewers")
60          )
61          self.reviewers_by_track = defaultdict(set)
62          for team in event_reviewer_teams(self.event).prefetch_related(
63              "members", "limit_tracks"
64          ):
65              if team.limit_tracks.exists():
66                  for track in team.limit_tracks.all():
67                      self.reviewers_by_track[track].update(team.members.all())
68              else:
69                  self.reviewers_by_track[None].update(team.members.all())
70          super().__init__(*args, **kwargs)
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1["L45–61: self.event = event … self.reviewers_by_track = def…"]
  B2{"L62: for team in event_reviewer_teams(self.event).prefetch_relat…"}
  B3{"L65: if team.limit_tracks.exists()"}
  B4{"L66: for track in team.limit_tracks.all()"}
  B5["L67: self.reviewers_by_track[track].update(team.members.all())"]
  B6["L69: self.reviewers_by_track[None].update(team.members.all())"]
  B7["L70: super().__init__(*args, **kwargs)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 --> B2
  B2 -- lặp --> B3
  B2 -- thoát vòng lặp --> B7
  B3 -- Đúng --> B4
  B3 -- Sai --> B6
  B4 -- thoát vòng lặp --> B2
  B4 -- lặp --> B5
  B5 --> B4
  B6 --> B2
  B7 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L62→L65 (lặp) | U166-WB-01 |
| 2 | L62→L70 (thoát vòng lặp) | U166-WB-01 |
| 3 | L65→L66 (Đúng) | U166-WB-01 |
| 4 | L65→L69 (Sai) | U166-WB-01 |
| 5 | L66→L62 (thoát vòng lặp) | U166-WB-01 |
| 6 | L66→L67 (lặp) | U166-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U166-WB-01 | Kịch bản dựng trong test: review assignment form init uses event defaults and groups teams | assert form.review_mapping == {}; assert form.reviewers.ordered_by == "name"; assert form.submissions.ordered_by == "title"; … (+2 assert) | L62→L65 (lặp); L62→L70 (thoát vòng lặp); L65→L66 (Đúng); L65→L69 (Sai); L66→L62 (thoát vòng lặp); L66→L67 (lặp) | Pass |

Test tương ứng (pytest node id):

- U166-WB-01: `Unit/bo_test_c2/test_U166_ReviewAssignmentForm___init.py::test_review_assignment_form_init_uses_event_defaults_and_groups_teams`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
