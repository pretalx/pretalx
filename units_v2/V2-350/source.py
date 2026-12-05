 167 |     @context
 168 |     @cached_property
 169 |     def submission_comment_count(self):
 170 |         if (
 171 |             self.submission
 172 |             and self.submission.pk
 173 |             and self.request.event.get_feature_flag("use_submission_comments")
 174 |         ):
 175 |             return self.submission.comments.count()
