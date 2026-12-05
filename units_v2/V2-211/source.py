  32 |     def to_representation(self, value):
  33 |         context = getattr(self.parent, "context", None) or {}
  34 |         if context.get("override_locale"):
  35 |             return str(value)
  36 |         return super().to_representation(value)
