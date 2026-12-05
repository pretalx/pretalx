  57 |     def get_locale_for_event(self, event) -> str:
  58 |         if self._speaker:
  59 |             return self._speaker.effective_locale
  60 |         return self.user.get_locale_for_event(event)
