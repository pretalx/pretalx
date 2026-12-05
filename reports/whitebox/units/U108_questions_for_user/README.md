# U108 · `questions_for_user`

**Đã phủ đủ C2: 12/12 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/submission/domain/queries/question.py`](../../../../src/pretalx/submission/domain/queries/question.py) dòng 53–90 |
| Độ phức tạp Radon (CC) | 10 |
| CFG | N = 17 nút, E = 22 cạnh |
| V(G) = số quyết định + 1 | 6 + 1 = 7 (= E − N + 2 = 22 − 17 + 2) |
| Nhánh C2 | 12/12 |
| Số test case | 7 |
| File test | [`test_submission_domain_queries_question_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_submission_domain_queries_question_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
53  def questions_for_user(event, user):
54      """Questions the user can see, with team-access filtering.
55  
56      A reviewer without submission edit perms is treated as a reviewer here
57      regardless of any other perms (e.g. event settings) they may also hold,
58      so they never see questions hidden from reviewers in review/listing views.
59      """
60      restricted_reviewer = (
61          not user.is_anonymous
62          and not user.has_perm("submission.orga_update_submission", event)
63          and is_reviewer(user, event)
64      )
65      if restricted_reviewer and can_view_speaker_names(user, event):
66          queryset = event.questions(manager="all_objects").filter(
67              Q(is_visible_to_reviewers=True) | Q(target=QuestionTarget.REVIEWER),
68              active=True,
69          )
70      elif restricted_reviewer:
71          # Anonymised review phase: reviewers see only public questions
72          queryset = event.questions.filter(is_public=True)
73      elif user.has_perm("submission.update_question", event):
74          # Organisers with edit permissions can see everything
75          queryset = event.questions(manager="all_objects").all()
76      elif user.has_perm("submission.orga_list_question", event):
77          # Other team members can either view all active questions
78          # or only questions open to reviewers
79          queryset = event.questions(manager="all_objects").all()
80      elif user.has_perm("submission.list_question", event):
81          # Anonymous and low-perm users see public questions only
82          queryset = event.questions.filter(is_public=True)
83      else:
84          return event.questions.none()
85  
86      if user.is_anonymous:
87          team_filter = Q(limit_teams__isnull=True)
88      else:
89          team_filter = Q(limit_teams__isnull=True) | Q(limit_teams__in=user.teams.all())
90      return queryset.filter(team_filter).select_related("event", "event__cfp").distinct()
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L60–65: if restricted_reviewer and can_view_speaker_names(user, eve…"}
  B2["L66: queryset = event.questions(manager=#quot;all_objects#quot;).filter("]
  B3{"L70: if restricted_reviewer"}
  B4["L72: queryset = event.questions.filter(is_public=True)"]
  B5{"L73: if user.has_perm('submission.update_question', event)"}
  B6["L75: queryset = event.questions(manager=#quot;all_objects#quot;).all()"]
  B7{"L76: if user.has_perm('submission.orga_list_question', event)"}
  B8["L79: queryset = event.questions(manager=#quot;all_objects#quot;).all()"]
  B9{"L80: if user.has_perm('submission.list_question', event)"}
  B10["L82: queryset = event.questions.filter(is_public=True)"]
  B11["L84: return event.questions.none()"]
  B12{"L86: if user.is_anonymous"}
  B13["L87: team_filter = Q(limit_teams__isnull=True)"]
  B14["L89: team_filter = Q(limit_teams__isnull=True) | Q(limit_teams__…"]
  B15["L90: return queryset.filter(team_filter).select_related(#quot;event#quot;,…"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B12
  B3 -- Đúng --> B4
  B3 -- Sai --> B5
  B4 --> B12
  B5 -- Đúng --> B6
  B5 -- Sai --> B7
  B6 --> B12
  B7 -- Đúng --> B8
  B7 -- Sai --> B9
  B8 --> B12
  B9 -- Đúng --> B10
  B9 -- Sai --> B11
  B10 --> B12
  B11 --> EXIT
  B12 -- Đúng --> B13
  B12 -- Sai --> B14
  B13 --> B15
  B14 --> B15
  B15 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L65→L66 (Đúng) | U108-WB-02 |
| 2 | L65→L70 (Sai) | U108-WB-01, U108-WB-04, U108-WB-03, U108-WB-07, U108-WB-05, U108-WB-06 |
| 3 | L70→L72 (Đúng) | U108-WB-03 |
| 4 | L70→L73 (Sai) | U108-WB-01, U108-WB-04, U108-WB-07, U108-WB-05, U108-WB-06 |
| 5 | L73→L75 (Đúng) | U108-WB-04 |
| 6 | L73→L76 (Sai) | U108-WB-01, U108-WB-07, U108-WB-05, U108-WB-06 |
| 7 | L76→L79 (Đúng) | U108-WB-05 |
| 8 | L76→L80 (Sai) | U108-WB-01, U108-WB-07, U108-WB-06 |
| 9 | L80→L82 (Đúng) | U108-WB-01, U108-WB-06 |
| 10 | L80→L84 (Sai) | U108-WB-07 |
| 11 | L86→L87 (Đúng) | U108-WB-06 |
| 12 | L86→L89 (Sai) | U108-WB-01, U108-WB-04, U108-WB-03, U108-WB-05, U108-WB-02 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U108-WB-01 | is_anonymous=False; perms={'submission.list_question'}; reviewer=False; can_names=False | expected_label='default' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-02 | is_anonymous=False; perms=set(); reviewer=True; can_names=True | expected_label='all_objects' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L66 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-03 | is_anonymous=False; perms=set(); reviewer=True; can_names=False | expected_label='default' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L72 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-04 | is_anonymous=False; perms={'submission.update_question'}; reviewer=False; can_names=False | expected_label='all_objects' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L75 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-05 | is_anonymous=False; perms={'submission.orga_list_question'}; reviewer=False; can_names=False | expected_label='all_objects' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L79 (Đúng); L86→L89 (Sai) | Pass |
| U108-WB-06 | is_anonymous=True; perms={'submission.list_question'}; reviewer=False; can_names=False | expected_label='default' ¦ assert result is expected; assert result.selected_related == ("event", "event__cfp"); assert result.distinct_called is True; … (+1 assert) | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L82 (Đúng); L86→L87 (Đúng) | Pass |
| U108-WB-07 | Kịch bản dựng trong test: returns none without permissions | assert question_queries.questions_for_user(event, user) == "NONE" | L65→L70 (Sai); L70→L73 (Sai); L73→L76 (Sai); L76→L80 (Sai); L80→L84 (Sai) | Pass |

Test tương ứng (pytest node id):

- U108-WB-01: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms4-False-False-default]`
- U108-WB-02: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms0-True-True-all_objects]`
- U108-WB-03: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms1-True-False-default]`
- U108-WB-04: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms2-False-False-all_objects]`
- U108-WB-05: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[False-perms3-False-False-all_objects]`
- U108-WB-06: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_branches[True-perms5-False-False-default]`
- U108-WB-07: `Unit/whitebox/test_submission_domain_queries_question_units.py::test_questions_for_user_returns_none_without_permissions`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
