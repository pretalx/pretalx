 513 |     @context
 514 |     @cached_property
 515 |     def signup_capacity(self):
 516 |         if not self.signup_enabled:
 517 |             return None
 518 |         return self.object.effective_signup_capacity
