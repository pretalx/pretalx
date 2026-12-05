 187 |     def __init__(self, *args, event=None, speaker=None, **kwargs):
 188 |         self.event = event
 189 |         self.speaker = speaker
 190 |         super().__init__(*args, **kwargs)
 191 | 
 192 |         if self.event and self.speaker and self.event.cfp.request_availabilities:
 193 |             self.fields["availabilities"] = AvailabilitiesField(
 194 |                 event=self.event,
 195 |                 instance=self.speaker,
 196 |                 required=self.event.cfp.require_availabilities,
 197 |                 label=_("Availability"),
 198 |             )
