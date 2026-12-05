  35 |     def clean(self):
  36 |         if self.read_only:
  37 |             raise forms.ValidationError(_("You are trying to change read-only data."))
  38 |         return super().clean()
