# U006 · `ReviewTable.__init__`

**Đã phủ đủ C2: 26/26 nhánh (100%)**

| Mục | Giá trị |
|---|---|
| Tệp nguồn | [`src/pretalx/orga/tables/submission.py`](../../../../src/pretalx/orga/tables/submission.py) dòng 606–709 |
| Độ phức tạp Radon (CC) | 27 |
| CFG | N = 30 nút, E = 41 cạnh |
| V(G) = số quyết định + 1 | 13 + 1 = 14 (đồ thị có P = 1 thành phần rời: E − N + 2P = 13) |
| Nhánh C2 | 26/26 |
| Số test case | 2 |
| File test | [`test_orga_tables_submission_units.py`](../../../../kiemthu_tests/Unit/whitebox/test_orga_tables_submission_units.py) |
| Chạy lại | `.\chay_test.ps1` (trong thư mục này) |

## 1. Mã nguồn

```python
606      def __init__(
607          self,
608          *args,
609          can_see_all_reviews=None,
610          is_reviewer=None,
611          can_view_speakers=None,
612          can_accept_submissions=None,
613          independent_categories=None,
614          aggregate_method=None,
615          request_user=None,
616          **kwargs,
617      ):
618          event = kwargs.get("event")
619          user = kwargs.get("user")
620          self.request_user = request_user or user
621          has_user = bool(event and user and user.pk)
622          if aggregate_method is None:
623              aggregate_method = (
624                  event.review_settings["aggregate_method"] if event else "mean"
625              )
626          if can_see_all_reviews is None:
627              can_see_all_reviews = self.get_can_see_all_reviews(event, user)
628          if is_reviewer is None:
629              is_reviewer = has_user and (
630                  user.has_perm("submission.create_review", event)
631                  or Review.objects.filter(user=user, submission__event=event).exists()
632              )
633          if can_view_speakers is None:
634              can_view_speakers = has_user and user.has_perm(
635                  "person.reviewer_list_speakerprofile", event
636              )
637          if can_accept_submissions is None:
638              can_accept_submissions = (
639                  has_user
640                  and user.has_perm("submission.accept_or_reject_submission", event)
641                  and event.submissions.filter(state=SubmissionStates.SUBMITTED).exists()
642              )
643          if independent_categories is None:
644              independent_categories = (
645                  event.score_categories.filter(is_independent=True, active=True)
646                  if event
647                  else []
648              )
649          self.aggregate_method = aggregate_method
650          self.can_see_all_reviews = can_see_all_reviews
651          self.is_reviewer = is_reviewer
652          self.can_view_speakers = can_view_speakers
653          self.can_accept_submissions = can_accept_submissions
654          self.independent_categories = list(independent_categories)
655  
656          extra_columns = []
657          for category in self.independent_categories:
658              column_name = f"independent_score_{category.pk}"
659              extra_columns.append(
660                  (
661                      column_name,
662                      IndependentScoreColumn(
663                          verbose_name=category.name,
664                          category=category,
665                          attrs={"td": {"class": "numeric text-center"}},
666                      ),
667                  )
668              )
669  
670          if self.can_accept_submissions:
671              header_html = render_to_string(
672                  "orga/tables/columns/review_actions_header.html", {"table": self}
673              )
674              extra_columns.append(
675                  (
676                      "actions",
677                      TemplateColumn(
678                          template_name="orga/tables/columns/review_actions.html",
679                          verbose_name=mark_safe(header_html),  # noqa: S308  -- static icon markup
680                          orderable=False,
681                          exclude_from_export=True,
682                          attrs={"td": {"class": "nowrap"}},
683                      ),
684                  )
685              )
686  
687          kwargs.setdefault("extra_columns", []).extend(extra_columns)
688          super().__init__(*args, **kwargs)
689  
690          if self.can_see_all_reviews:
691              if aggregate_method == "median":
692                  self.exclude.append("mean_score")
693              else:
694                  self.exclude.append("median_score")
695          else:
696              self.exclude.extend(["median_score", "mean_score"])
697  
698          if not self.is_reviewer:
699              self.exclude.append("user_score")
700  
701          if not self.can_view_speakers:
702              self.exclude.append("speakers")
703  
704          if (
705              "tags" not in self.exclude
706              and not self.for_export
707              and not (self.filterset and self.filterset.is_set("tags"))
708          ):
709              self.exclude.append("tags")
```

## 2. Đồ thị luồng điều khiển (CFG)

Mỗi nút là một khối lệnh chạy liền nhau; nút hình thoi kết thúc bằng một quyết định.

```mermaid
flowchart TD
  START(["Bắt đầu"])
  B1{"L618–622: if aggregate_method is None"}
  B2["L623: aggregate_method = ("]
  B3{"L626: if can_see_all_reviews is None"}
  B4["L627: can_see_all_reviews = self.get_can_see_all_reviews(event, u…"]
  B5{"L628: if is_reviewer is None"}
  B6["L629: is_reviewer = has_user and ("]
  B7{"L633: if can_view_speakers is None"}
  B8["L634: can_view_speakers = has_user and user.has_perm("]
  B9{"L637: if can_accept_submissions is None"}
  B10["L638: can_accept_submissions = ("]
  B11{"L643: if independent_categories is None"}
  B12["L644: independent_categories = ("]
  B13["L649–656: self.aggregate_method = aggre… … extra_columns = []"]
  B14{"L657: for category in self.independent_categories"}
  B15["L658–659: column_name = f#quot;independ… … extra_columns.append("]
  B16{"L670: if self.can_accept_submissions"}
  B17["L671: header_html = render_to_string("]
  B18{"L687–690: if self.can_see_all_reviews"}
  B19{"L691: if aggregate_method == 'median'"}
  B20["L692: self.exclude.append(#quot;mean_score#quot;)"]
  B21["L694: self.exclude.append(#quot;median_score#quot;)"]
  B22["L696: self.exclude.extend([#quot;median_score#quot;, #quot;mean_score#quot;])"]
  B23{"L698: if not self.is_reviewer"}
  B24["L699: self.exclude.append(#quot;user_score#quot;)"]
  B25{"L701: if not self.can_view_speakers"}
  B26["L702: self.exclude.append(#quot;speakers#quot;)"]
  B27{"L704: if 'tags' not in self.exclude and (not self.for_export) and…"}
  B28["L709: self.exclude.append(#quot;tags#quot;)"]
  EXIT(["Kết thúc"])
  START --> B1
  B1 -- Đúng --> B2
  B1 -- Sai --> B3
  B2 --> B3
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
  B13 --> B14
  B14 -- lặp --> B15
  B14 -- thoát vòng lặp --> B16
  B15 --> B14
  B16 -- Đúng --> B17
  B16 -- Sai --> B18
  B18 -- Đúng --> B19
  B18 -- Sai --> B22
  B19 -- Đúng --> B20
  B19 -- Sai --> B21
  B20 --> B23
  B21 --> B23
  B22 --> B23
  B23 -- Đúng --> B24
  B23 -- Sai --> B25
  B24 --> B25
  B25 -- Đúng --> B26
  B25 -- Sai --> B27
  B26 --> B27
  B27 -- Đúng --> B28
  B27 -- Sai --> EXIT
  B28 --> EXIT
```

## 3. Danh sách nhánh và test case phủ

| # | Nhánh | Test case phủ |
|---:|---|---|
| 1 | L622→L623 (Đúng) | U006-WB-02 |
| 2 | L622→L626 (Sai) | U006-WB-01 |
| 3 | L626→L627 (Đúng) | U006-WB-02 |
| 4 | L626→L628 (Sai) | U006-WB-01 |
| 5 | L628→L629 (Đúng) | U006-WB-02 |
| 6 | L628→L633 (Sai) | U006-WB-01 |
| 7 | L633→L634 (Đúng) | U006-WB-02 |
| 8 | L633→L637 (Sai) | U006-WB-01 |
| 9 | L637→L638 (Đúng) | U006-WB-02 |
| 10 | L637→L643 (Sai) | U006-WB-01 |
| 11 | L643→L644 (Đúng) | U006-WB-02 |
| 12 | L643→L649 (Sai) | U006-WB-01 |
| 13 | L657→L658 (lặp) | U006-WB-02 |
| 14 | L657→L670 (thoát vòng lặp) | U006-WB-02, U006-WB-01 |
| 15 | L670→L671 (Đúng) | U006-WB-02 |
| 16 | L670→L687 (Sai) | U006-WB-01 |
| 17 | L690→L691 (Đúng) | U006-WB-02, U006-WB-01 |
| 18 | L690→L696 (Sai) | U006-WB-01 |
| 19 | L691→L692 (Đúng) | U006-WB-02 |
| 20 | L691→L694 (Sai) | U006-WB-01 |
| 21 | L698→L699 (Đúng) | U006-WB-01 |
| 22 | L698→L701 (Sai) | U006-WB-02, U006-WB-01 |
| 23 | L701→L702 (Đúng) | U006-WB-01 |
| 24 | L701→L704 (Sai) | U006-WB-02, U006-WB-01 |
| 25 | L704→L709 (Đúng) | U006-WB-02 |
| 26 | L704→thoát hàm (Sai) | U006-WB-01 |

## 4. Test case

| Mã TC | Đầu vào | Kết quả mong đợi | Nhánh phủ | Thực tế |
|---|---|---|---|---|
| U006-WB-01 | Kịch bản dựng trong test: review table init explicit flags and tags exclude branches | assert table_mean.request_user is request_user; assert "median_score" in table_mean.exclude; assert "tags" not in table_mean.exclude; … (+2 assert) | L622→L626 (Sai); L626→L628 (Sai); L628→L633 (Sai); L633→L637 (Sai); L637→L643 (Sai); L643→L649 (Sai); L657→L670 (thoát vòng lặp); L670→L687 (Sai); L690→L691 (Đúng); L690→L696 (Sai); L691→L694 (Sai); L698→L699 (Đúng); L698→L701 (Sai); L701→L702 (Đúng); L701→L704 (Sai); L704→thoát hàm (Sai) | Pass |
| U006-WB-02 | Kịch bản dựng trong test: review table init resolves from event and user | assert table.aggregate_method == "median"; assert table.can_see_all_reviews is True; assert table.is_reviewer is True; … (+10 assert) | L622→L623 (Đúng); L626→L627 (Đúng); L628→L629 (Đúng); L633→L634 (Đúng); L637→L638 (Đúng); L643→L644 (Đúng); L657→L658 (lặp); L657→L670 (thoát vòng lặp); L670→L671 (Đúng); L690→L691 (Đúng); L691→L692 (Đúng); L698→L701 (Sai); L701→L704 (Sai); L704→L709 (Đúng) | Pass |

Test tương ứng (pytest node id):

- U006-WB-01: `Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_init_explicit_flags_and_tags_exclude_branches`
- U006-WB-02: `Unit/whitebox/test_orga_tables_submission_units.py::test_review_table_init_resolves_from_event_and_user`

## 5. Chạy lại

```powershell
.\chay_test.ps1
```

Script chạy đúng các test case ở trên, đo lại bằng coverage.py rồi in bảng nhánh đã phủ/chưa phủ của riêng unit này.
