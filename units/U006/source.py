 606 |     def __init__(
 607 |         self,
 608 |         *args,
 609 |         can_see_all_reviews=None,
 610 |         is_reviewer=None,
 611 |         can_view_speakers=None,
 612 |         can_accept_submissions=None,
 613 |         independent_categories=None,
 614 |         aggregate_method=None,
 615 |         request_user=None,
 616 |         **kwargs,
 617 |     ):
 618 |         event = kwargs.get("event")
 619 |         user = kwargs.get("user")
 620 |         self.request_user = request_user or user
 621 |         has_user = bool(event and user and user.pk)
 622 |         if aggregate_method is None:
 623 |             aggregate_method = (
 624 |                 event.review_settings["aggregate_method"] if event else "mean"
 625 |             )
 626 |         if can_see_all_reviews is None:
 627 |             can_see_all_reviews = self.get_can_see_all_reviews(event, user)
 628 |         if is_reviewer is None:
 629 |             is_reviewer = has_user and (
 630 |                 user.has_perm("submission.create_review", event)
 631 |                 or Review.objects.filter(user=user, submission__event=event).exists()
 632 |             )
 633 |         if can_view_speakers is None:
 634 |             can_view_speakers = has_user and user.has_perm(
 635 |                 "person.reviewer_list_speakerprofile", event
 636 |             )
 637 |         if can_accept_submissions is None:
 638 |             can_accept_submissions = (
 639 |                 has_user
 640 |                 and user.has_perm("submission.accept_or_reject_submission", event)
 641 |                 and event.submissions.filter(state=SubmissionStates.SUBMITTED).exists()
 642 |             )
 643 |         if independent_categories is None:
 644 |             independent_categories = (
 645 |                 event.score_categories.filter(is_independent=True, active=True)
 646 |                 if event
 647 |                 else []
 648 |             )
 649 |         self.aggregate_method = aggregate_method
 650 |         self.can_see_all_reviews = can_see_all_reviews
 651 |         self.is_reviewer = is_reviewer
 652 |         self.can_view_speakers = can_view_speakers
 653 |         self.can_accept_submissions = can_accept_submissions
 654 |         self.independent_categories = list(independent_categories)
 655 | 
 656 |         extra_columns = []
 657 |         for category in self.independent_categories:
 658 |             column_name = f"independent_score_{category.pk}"
 659 |             extra_columns.append(
 660 |                 (
 661 |                     column_name,
 662 |                     IndependentScoreColumn(
 663 |                         verbose_name=category.name,
 664 |                         category=category,
 665 |                         attrs={"td": {"class": "numeric text-center"}},
 666 |                     ),
 667 |                 )
 668 |             )
 669 | 
 670 |         if self.can_accept_submissions:
 671 |             header_html = render_to_string(
 672 |                 "orga/tables/columns/review_actions_header.html", {"table": self}
 673 |             )
 674 |             extra_columns.append(
 675 |                 (
 676 |                     "actions",
 677 |                     TemplateColumn(
 678 |                         template_name="orga/tables/columns/review_actions.html",
 679 |                         verbose_name=mark_safe(header_html),  # noqa: S308  -- static icon markup
 680 |                         orderable=False,
 681 |                         exclude_from_export=True,
 682 |                         attrs={"td": {"class": "nowrap"}},
 683 |                     ),
 684 |                 )
 685 |             )
 686 | 
 687 |         kwargs.setdefault("extra_columns", []).extend(extra_columns)
 688 |         super().__init__(*args, **kwargs)
 689 | 
 690 |         if self.can_see_all_reviews:
 691 |             if aggregate_method == "median":
 692 |                 self.exclude.append("mean_score")
 693 |             else:
 694 |                 self.exclude.append("median_score")
 695 |         else:
 696 |             self.exclude.extend(["median_score", "mean_score"])
 697 | 
 698 |         if not self.is_reviewer:
 699 |             self.exclude.append("user_score")
 700 | 
 701 |         if not self.can_view_speakers:
 702 |             self.exclude.append("speakers")
 703 | 
 704 |         if (
 705 |             "tags" not in self.exclude
 706 |             and not self.for_export
 707 |             and not (self.filterset and self.filterset.is_set("tags"))
 708 |         ):
 709 |             self.exclude.append("tags")
