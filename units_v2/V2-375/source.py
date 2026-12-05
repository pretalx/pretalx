 122 |     def clean(self):
 123 |         super().clean()
 124 |         if self.hidden and self.pk and self.is_in_use:
 125 |             raise ValidationError({"hidden": ROOM_IN_USE_ERROR})
