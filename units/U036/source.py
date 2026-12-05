 770 |     def _load_all_scores(self):
 771 |         try:
 772 |             submission_ids = [row.record.pk for row in self.rows]
 773 |         except (
 774 |             AttributeError,
 775 |             TypeError,
 776 |         ):  # pragma: no cover -- defensive fallback for partially-initialised tables
 777 |             submission_ids = [submission.pk for submission in self.data]
 778 | 
 779 |         if not submission_ids:
 780 |             self._scores_cache = {}
 781 |             return
 782 | 
 783 |         independent_ids = [cat.pk for cat in self.independent_categories]
 784 |         reviews = Review.objects.filter(
 785 |             submission_id__in=submission_ids
 786 |         ).prefetch_related("scores")
 787 | 
 788 |         # Build cache: {submission_id: {category_id: score}}
 789 |         self._scores_cache = {}
 790 | 
 791 |         if self.can_see_all_reviews:
 792 |             mapping = defaultdict(lambda: defaultdict(list))
 793 |             for review in reviews:
 794 |                 for score in review.scores.all():
 795 |                     if score.category_id in independent_ids:
 796 |                         mapping[review.submission_id][score.category_id].append(
 797 |                             score.value
 798 |                         )
 799 | 
 800 |             aggregate = (
 801 |                 statistics.median
 802 |                 if self.aggregate_method == "median"
 803 |                 else statistics.fmean
 804 |             )
 805 |             for submission_id, categories in mapping.items():
 806 |                 self._scores_cache[submission_id] = {
 807 |                     cat_id: round(aggregate(values), 1)
 808 |                     for cat_id, values in categories.items()
 809 |                 }
 810 |         else:
 811 |             for review in reviews:
 812 |                 if review.user_id == self.request_user.pk:
 813 |                     self._scores_cache[review.submission_id] = {
 814 |                         score.category_id: score.value
 815 |                         for score in review.scores.all()
 816 |                         if score.category_id in independent_ids
 817 |                     }
