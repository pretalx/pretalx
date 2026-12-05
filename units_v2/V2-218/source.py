 201 |     def perform_destroy(self, instance):
 202 |         if instance.answers.exists():
 203 |             raise exceptions.ValidationError(
 204 |                 "You cannot delete an option object that has been used in answers."
 205 |             )
 206 |         with transaction.atomic():
 207 |             instance.logged_actions().delete()
 208 |             return super().perform_destroy(instance)
