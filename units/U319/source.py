  94 |     @cached_property
  95 |     def can_change_submissions(self):
  96 |         return self.event and self.request.user.has_perm(
  97 |             "submission.orga_update_submission", self.event
  98 |         )
