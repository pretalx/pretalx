 270 |     def add_speaker_to(self, submission, *, user=None):
 271 |         if not self.has_speaker_data:
 272 |             return None
 273 |         speaker = self._resolve_speaker(user)
 274 |         add_speaker(submission, speaker, log_user=user)
 275 |         if speaker.user_id:
 276 |             notify_speaker_added(
 277 |                 submission, speaker, locale=self.cleaned_data.get("locale") or None
 278 |             )
 279 |         else:
 280 |             self._send_invite_if_requested(speaker, submission=submission, user=user)
 281 |         return speaker
