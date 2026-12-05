 241 |     def _resolve_speaker(self, user):
 242 |         data = self.cleaned_data
 243 |         speaker = data.get("speaker")
 244 |         if isinstance(speaker, SpeakerProfile):
 245 |             return speaker
 246 |         if (email := data.get("email")) and (
 247 |             existing := speaker_by_email(self.event, email)
 248 |         ):
 249 |             return existing
 250 |         self.created_profile = True
 251 |         return create_speaker_profile(
 252 |             self.event,
 253 |             name=data.get("name") or None,
 254 |             email=data.get("email") or None,
 255 |             locale=data.get("locale") or None,
 256 |             log_user=user,
 257 |         )
