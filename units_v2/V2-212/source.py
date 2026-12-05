 118 |     def validate_submission(self, value):
 119 |         if self.event.reviews.filter(
 120 |             user=self.context["request"].user, submission=value
 121 |         ).exists():
 122 |             raise ValidationError("You have already reviewed this submission.")
 123 |         return value
