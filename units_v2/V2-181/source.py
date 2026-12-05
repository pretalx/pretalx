 520 |     @context
 521 |     @cached_property
 522 |     def read_only(self):
 523 |         if self.submission.speakers.filter(user=self.request.user).exists():
 524 |             return True
 525 |         if self.object and not self.object._state.adding:
 526 |             return not self.request.user.has_perm(
 527 |                 "submission.update_review", self.get_object()
 528 |             )
 529 |         return not self.request.user.has_perm(
 530 |             "submission.review_submission", self.get_object() or self.submission
 531 |         )
