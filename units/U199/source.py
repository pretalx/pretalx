 683 |     @cached_property
 684 |     def requires_signup(self) -> bool:
 685 |         annotated = getattr(self, "_annotated_requires_signup", None)
 686 |         if annotated is not None:
 687 |             return annotated
 688 |         if self.attendee_signup_required is not None:
 689 |             return self.attendee_signup_required
 690 |         track_requires = bool(self.track_id and self.track.attendee_signup_required)
 691 |         if not self.submission_type_id:
 692 |             # Unsaved instance may not have a submission type yet
 693 |             return track_requires
 694 |         return track_requires or self.submission_type.attendee_signup_required
