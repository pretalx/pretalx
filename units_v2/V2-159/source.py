  72 |     @cached_property
  73 |     def locale(self):
  74 |         locale = self.options.get("locale")
  75 |         if locale in self.event.locales:
  76 |             return locale
  77 |         if self.all_locales and locale in (None, ALL_LOCALES):
  78 |             return None
  79 |         return self.event.locale
