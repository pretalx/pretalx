 349 |     def __init__(self, *args, can_view_speakers=None, **kwargs):
 350 |         super().__init__(*args, **kwargs)
 351 | 
 352 |         if can_view_speakers is None:
 353 |             can_view_speakers = self.has_event_permission(
 354 |                 "person.orga_list_speakerprofile"
 355 |             )
 356 |         self.can_view_speakers = can_view_speakers
 357 |         self.exclude = list(self.exclude)
 358 | 
 359 |         if not can_view_speakers:
 360 |             self.exclude += ["speakers", "speaker_ids"]
 361 |         if not self.has_update_permission:
 362 |             self.exclude += ["is_featured", "actions", "internal_notes"]
 363 |         if not (self.has_update_permission and can_view_speakers):
 364 |             self.exclude += ["speaker_emails"]
 365 |         if not (self.event and self.event.get_feature_flag("attendee_signup")):
 366 |             self.exclude += ["requires_signup", "attendee_signup_count"]
