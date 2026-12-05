 569 |     def perform_destroy(self, instance):
 570 |         if not can_delete_submission_type(instance):
 571 |             raise serializers.ValidationError(
 572 |                 "This session type is in use in a proposal and cannot be deleted."
 573 |             )
 574 |         try:
 575 |             super().perform_destroy(instance)
 576 |         except ProtectedError as e:  # pragma: no cover -- race fallback
 577 |             raise serializers.ValidationError(
 578 |                 "This session type is in use in a proposal and cannot be deleted."
 579 |             ) from e
