 238 |     def has_changed(self, initial, data):
 239 |         if self.disabled:
 240 |             return False
 241 |         upload, text = self._unpack(data)
 242 |         return upload is not None or text != self.widget.decompress(initial)[1]
