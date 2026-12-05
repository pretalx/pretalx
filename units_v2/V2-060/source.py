  75 |     @cached_property
  76 |     def extra_forms(self):
  77 |         if not self.extra_forms_signal:
  78 |             return []
  79 |         signal = import_string(self.extra_forms_signal)
  80 |         sender = getattr(self.request, "event", None)
  81 |         kwargs = self.get_form_kwargs()
  82 |         forms = []
  83 |         for _receiver, response in signal.send_robust(
  84 |             sender=sender, request=self.request, **kwargs
  85 |         ):
  86 |             if isinstance(response, Exception):
  87 |                 continue
  88 |             if isinstance(response, list):
  89 |                 forms.extend(response)
  90 |             elif response:
  91 |                 forms.append(response)
  92 |         return forms
