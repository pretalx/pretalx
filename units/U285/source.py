  86 |     def __init__(self, *args, **kwargs):
  87 |         super().__init__(*args, **kwargs)
  88 |         self.stored_password = self.fields["smtp_password"].initial or ""
  89 |         if self.stored_password:
  90 |             self.fields["smtp_password"].initial = ENCRYPTED_PASSWORD_PLACEHOLDER
