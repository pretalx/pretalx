  51 |     def perform_destroy(self, instance):
  52 |         if not can_delete_access_code(instance):
  53 |             raise exceptions.ValidationError(
  54 |                 "You cannot delete an access code that has been used already."
  55 |             )
  56 |         super().perform_destroy(instance)
