 601 |     def perform_destroy(self, instance):
 602 |         if not can_delete_track(instance):
 603 |             raise serializers.ValidationError(
 604 |                 "This track is in use in a proposal and cannot be deleted."
 605 |             )
 606 |         try:
 607 |             super().perform_destroy(instance)
 608 |         except ProtectedError as e:  # pragma: no cover -- race fallback
 609 |             raise serializers.ValidationError(
 610 |                 "This track is in use in a proposal and cannot be deleted."
 611 |             ) from e
