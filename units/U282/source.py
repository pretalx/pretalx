 503 |     @property
 504 |     def submitted_organiser(self):
 505 |         if not self.is_bound:
 506 |             return None
 507 |         try:
 508 |             return self.fields["organiser"].clean(
 509 |                 self.data.get(self.add_prefix("organiser"))
 510 |             )
 511 |         except forms.ValidationError:
 512 |             return None
