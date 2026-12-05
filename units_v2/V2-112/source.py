 513 |     @cached_property
 514 |     def named_plugin_locales(self) -> list:
 515 |         locale_names = copy.copy(LANGUAGE_NAMES)
 516 |         locale_names.update(self.named_locales)
 517 |         result = {}
 518 |         for _receiver, locales in register_locales.send(sender=self):
 519 |             for locale in locales:
 520 |                 if isinstance(locale, tuple):
 521 |                     result[locale[0]] = locale[1]
 522 |                 else:
 523 |                     result[locale] = locale_names.get(locale, locale)
 524 |         return result
