  82 |     def __init__(self, *args, **kwargs):
  83 |         super().__init__(*args, **kwargs)
  84 |         self._review_choices_by_track = {}
  85 |         for submission in self.submissions:
  86 |             initial_assignments = self.review_mapping[
  87 |                 "submission_to_assigned_reviewers"
  88 |             ].get(submission.id, [])
  89 | 
  90 |             self.fields[submission.code] = forms.MultipleChoiceField(
  91 |                 choices=self.get_review_choices_by_track(submission.track),
  92 |                 widget=EnhancedSelectMultiple,
  93 |                 initial=initial_assignments,
  94 |                 label=submission.title,
  95 |                 required=False,
  96 |             )
