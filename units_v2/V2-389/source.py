 266 |     def clean(self):
 267 |         super().clean()
 268 |         if self.start and self.end and self.start > self.end:
 269 |             raise ValidationError(
 270 |                 {"end": _("The end of a phase has to be after its start.")}
 271 |             )
