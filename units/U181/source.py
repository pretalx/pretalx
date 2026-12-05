  72 |     def get_queryset(self):
  73 |         if self.request.user.is_anonymous:
  74 |             return Feedback.objects.none()
  75 | 
  76 |         queryset = Feedback.objects.filter(talk__event=self.event).select_related(
  77 |             "talk", "talk__event", "speaker"
  78 |         )
  79 |         if self.check_expanded_fields("submission"):
  80 |             queryset = queryset.select_related("talk__submission_type", "talk__track")
  81 |         if self.check_expanded_fields("speaker"):
  82 |             queryset = queryset.select_related(
  83 |                 "speaker__user", "speaker__profile_picture"
  84 |             )
  85 |         if fields := self.check_expanded_fields(
  86 |             "submission.track", "submission.submission_type"
  87 |         ):
  88 |             queryset = queryset.select_related(
  89 |                 *[field.replace("submission.", "talk__", 1) for field in fields]
  90 |             )
  91 |         return queryset
