 136 |     def validate_description(self, value):
 137 |         if self.instance and self.instance.submission:
 138 |             raise ValidationError(
 139 |                 "Description can only be edited if there is no submission associated with the slot. Otherwise, update the submission abstract."
 140 |             )
 141 |         return value
