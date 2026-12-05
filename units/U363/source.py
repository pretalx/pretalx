 181 |     def __init__(self, *args, **kwargs):
 182 |         super().__init__(*args, **kwargs)
 183 |         self.exclude = list(self.exclude)
 184 |         if not self.event.get_feature_flag("attendee_signup"):
 185 |             self.exclude.append("attendee_signup_required")
