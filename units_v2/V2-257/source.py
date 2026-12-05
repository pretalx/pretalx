 218 |     def value(self, **kwargs):
 219 |         result = super().value(**kwargs)
 220 |         if result == self.placeholder:
 221 |             return ""
 222 |         return result
