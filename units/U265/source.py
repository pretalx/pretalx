 497 |     @context
 498 |     @cached_property
 499 |     def signup_enabled(self):
 500 |         return (
 501 |             self.request.event.get_feature_flag("attendee_signup")
 502 |             and self.object.requires_signup
 503 |             and self.object.state in SubmissionStates.accepted_states
 504 |         )
