 207 |     def get_speaker(self, event, create=True, origin=SpeakerProfileOrigin.CFP):
 208 |         """Retrieve (and/or create) SpeakerProfile for this user.
 209 | 
 210 |         With create=False, returns None instead of creating a profile when the
 211 |         user has none for the event.
 212 |         origin is only applied when a profile is created.
 213 |         """
 214 |         if speaker := self.speaker_cache.get(event.pk):
 215 |             return speaker
 216 | 
 217 |         if hasattr(self, "_speakers") and len(self._speakers) == 1:
 218 |             speaker = self._speakers[0]
 219 |             if speaker.event_id == event.pk:
 220 |                 self.speaker_cache[event.pk] = speaker
 221 |                 return speaker
 222 | 
 223 |         try:
 224 |             speaker = self.profiles.select_related("profile_picture").get(event=event)
 225 |             speaker.user = self
 226 |             speaker.event = event
 227 |         except ObjectDoesNotExist:
 228 |             if not create:
 229 |                 return None
 230 |             speaker = SpeakerProfile(
 231 |                 event=event, user=self, name=self.name, origin=origin
 232 |             )
 233 |             speaker.save()
 234 | 
 235 |         self.speaker_cache[event.pk] = speaker
 236 |         return speaker
