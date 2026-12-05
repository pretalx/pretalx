  57 |     @cached_property
  58 |     def user(self):
  59 |         user = getattr(self.request, "user", None)
  60 |         if not user:
  61 |             return ""
  62 |         if self.request.user.is_anonymous:
  63 |             return "an anonymous user"
  64 |         return f"{self.request.user.name} <{self.request.user.email}>"
