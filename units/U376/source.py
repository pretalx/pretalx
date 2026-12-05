 100 |     @context
 101 |     @cached_property
 102 |     def can_accept_submissions(self):
 103 |         return self.request.event.submissions.filter(
 104 |             state=SubmissionStates.SUBMITTED
 105 |         ).exists() and self.request.user.has_perm(
 106 |             "submission.accept_or_reject_submission", self.request.event
 107 |         )
