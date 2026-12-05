 752 |     @cached_property
 753 |     def submissions_reviewed(self):
 754 |         if not self.request_user or not self.request_user.pk:
 755 |             return Review.objects.none()
 756 |         return Review.objects.filter(
 757 |             user=self.request_user, submission__event=self.event
 758 |         ).values_list("submission_id", flat=True)
