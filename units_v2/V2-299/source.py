 168 |     def render_sample(self, event):
 169 |         if callable(self._sample):
 170 |             return self._sample(event)
 171 |         return self._sample
