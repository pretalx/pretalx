  51 |     def get_serializer_context(self):
  52 |         context = super().get_serializer_context()
  53 |         context["api_version"] = self.api_version
  54 |         locale = self.request.GET.get("lang")
  55 |         if self.event and locale and locale in self.event.locales:
  56 |             context["override_locale"] = locale
  57 |         return context
