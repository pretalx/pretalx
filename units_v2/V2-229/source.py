 247 |     @context
 248 |     @cached_property
 249 |     def drafts(self):
 250 |         drafts = list(
 251 |             Submission.all_objects.filter(
 252 |                 event=self.request.event,
 253 |                 speakers__user=self.request.user,
 254 |                 state=SubmissionStates.DRAFT,
 255 |             ).with_cfp_page_data()
 256 |         )
 257 |         for draft in drafts:
 258 |             draft.event = self.request.event
 259 |         return drafts
