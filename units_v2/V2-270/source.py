  33 |     def default(self, obj):
  34 |         if isinstance(obj, LazyI18nString):
  35 |             return str(obj)
  36 |         return super().default(obj)
