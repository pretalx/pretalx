 429 |     def get_form_kwargs(self):
 430 |         kwargs = {}
 431 |         event = getattr(self.request, "event", None)
 432 |         if event and issubclass(self.form_class, PretalxI18nModelForm):
 433 |             kwargs["locales"] = event.locales
 434 |             kwargs["event"] = event
 435 |         return kwargs
