 730 |     @cached_property
 731 |     def signup_status(self) -> str | None:
 732 |         if hasattr(self, "_annotated_signup_status"):
 733 |             return self._annotated_signup_status
 734 |         if not self.event.get_feature_flag("attendee_signup"):
 735 |             return None
 736 |         if not self.requires_signup:
 737 |             return None
 738 |         capacity = self.effective_signup_capacity
 739 |         if capacity is not None and self.confirmed_signup_count >= capacity:
 740 |             return SignupStatus.FULL
 741 |         return SignupStatus.OPEN
