 606 |     @context
 607 |     @cached_property
 608 |     def new_speaker_form(self):
 609 |         if not self.submission:
 610 |             return AddSpeakerForm(
 611 |                 data=self.request.POST if self.request.method == "POST" else None,
 612 |                 event=self.request.event,
 613 |                 prefix="speaker",
 614 |             )
