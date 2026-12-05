 171 |     def clean(self):
 172 |         super().clean()
 173 |         if self.email:
 174 |             self.email = self.email.lower().strip()
 175 |         validate_email_unique(
 176 |             self.email, exclude_user=None if self._state.adding else self
 177 |         )
