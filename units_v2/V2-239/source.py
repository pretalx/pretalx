 244 |     def bound_data(self, data, initial):
 245 |         if self.disabled:
 246 |             return initial
 247 |         _upload, text = self._unpack(data)
 248 |         return [initial, text]
