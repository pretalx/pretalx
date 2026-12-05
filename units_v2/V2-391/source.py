 487 |     def get_content_locale_display(self):
 488 |         locale_names = dict(self.event.named_content_locales)
 489 |         if self.content_locale not in locale_names:
 490 |             locale_names = dict(self.event.available_content_locales)
 491 |         return str(locale_names.get(self.content_locale, self.content_locale))
