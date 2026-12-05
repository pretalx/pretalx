  58 |     @context
  59 |     def can_submit(self):
  60 |         if self.request.event.cfp.is_open_without_access_code:
  61 |             return True
  62 |         return bool(self.access_code and self.access_code.is_valid)
