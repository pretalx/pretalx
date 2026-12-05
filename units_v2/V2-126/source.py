 440 |     def __init__(self, *args, event, option_formset=None, **kwargs):
 441 |         super().__init__(*args, **kwargs)
 442 |         self.event = event
 443 |         self.option_formset = option_formset
 444 |         self.instance.event = event
 445 |         self.target = self.instance.target
 446 |         self.fields["icon"].required = False
 447 |         self.fields["identifier"].required = False
 448 |         if self.target == QuestionTarget.REVIEWER:
 449 |             self.fields.pop("is_visible_to_reviewers")
 450 |         if self.target != QuestionTarget.SUBMISSION or not event.has_active_tracks:
 451 |             self.fields.pop("tracks")
 452 |         else:
 453 |             self.fields["tracks"].queryset = event.tracks.all()
 454 |         if (
 455 |             self.target != QuestionTarget.SUBMISSION
 456 |             or not event.submission_types.count()
 457 |         ):
 458 |             self.fields.pop("submission_types")
 459 |         else:
 460 |             self.fields["submission_types"].queryset = event.submission_types.all()
 461 |         self.fields["limit_teams"].queryset = event.teams.all()
