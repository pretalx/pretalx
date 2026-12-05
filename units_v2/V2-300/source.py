  45 |     def get_display_name(self, event=None, allow_empty=False) -> str:
  46 |         speaker = self._speaker
  47 |         if speaker is None and event is not None:
  48 |             speaker = self.user.get_speaker(event, create=False)
  49 |         return (speaker or self.user).get_display_name(allow_empty=allow_empty)
