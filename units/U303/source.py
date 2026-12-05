 200 |     @cached_property
 201 |     def signup_status(self) -> str | None:
 202 |         if hasattr(self, "_annotated_signup_status"):
 203 |             return self._annotated_signup_status
 204 |         if not self.submission_id:
 205 |             return None
 206 |         return self.submission.signup_status
