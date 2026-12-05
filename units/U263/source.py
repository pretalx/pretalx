 101 |     @context
 102 |     @cached_property
 103 |     def profile_form(self):
 104 |         bind = is_form_bound(self.request, "profile")
 105 |         return SpeakerProfileForm(
 106 |             instance=self.request.user.get_speaker(self.request.event),
 107 |             event=self.request.event,
 108 |             read_only=not self.can_edit_speaker,
 109 |             with_email=False,
 110 |             field_configuration=self.request.event.cfp_flow.get_step_config(
 111 |                 "profile"
 112 |             ).get("fields"),
 113 |             data=self.request.POST if bind else None,
 114 |             files=self.request.FILES if bind else None,
 115 |         )
