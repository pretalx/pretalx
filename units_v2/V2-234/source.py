  45 |     def get_many(self, keys: list[str]) -> dict[str, str]:
  46 |         values = self.cache.get_many(self._prefix_keys(keys))
  47 |         newvalues = {}
  48 |         for key, value in values.items():
  49 |             newvalues[self._strip_prefix(key)] = value
  50 |         return newvalues
