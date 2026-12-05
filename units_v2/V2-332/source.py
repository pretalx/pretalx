 194 |     @cached_property
 195 |     def reviews_missing(self):
 196 |         is_reviewer = bool(
 197 |             user_reviewer_teams_in_event(self.request.user, self.request.event)
 198 |         )
 199 |         if not is_reviewer:
 200 |             return 0
 201 |         return unreviewed_submissions_for_user(
 202 |             self.request.event, self.request.user
 203 |         ).count()
