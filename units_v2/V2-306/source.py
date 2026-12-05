 141 |     @property
 142 |     def speaker_only_recipients(self):
 143 |         cleaned_data = getattr(self, "cleaned_data", None)
 144 |         if not cleaned_data or not cleaned_data.get("speakers"):
 145 |             return False
 146 |         has_submission_recipients = cleaned_data.get("submissions") or self.has_filters
 147 |         return not has_submission_recipients
