  49 |     @context
  50 |     @cached_property
  51 |     def access_code(self):
  52 |         code = self.request.GET.get("access_code")
  53 |         if code:
  54 |             return self.request.event.submitter_access_codes.filter(
  55 |                 code__iexact=code
  56 |             ).first()
