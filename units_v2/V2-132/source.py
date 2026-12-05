 117 |     def get_with_fallback(self, data, key):
 118 |         """
 119 |         Get key from dictionary, or fall back to `self.instance` if it exists.
 120 |         Handy for validating data in partial updates.
 121 |         (Yes, not terribly safe, but better than nothing.)
 122 |         """
 123 |         if key in data:
 124 |             return data[key]
 125 |         if self.instance:
 126 |             return getattr(self.instance, key, None)
