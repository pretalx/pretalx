 111 |     def clear(self, path, commit=False):
 112 |         """Delete a preference parameter specified by its dotted path.
 113 | 
 114 |         The key and any child keys will be deleted. Invalid keys will be ignored
 115 |         silently.
 116 |         """
 117 |         parent, key = self._retrieve_parent(path, create=False)
 118 | 
 119 |         if isinstance(parent, dict):
 120 |             parent.pop(key, None)
 121 | 
 122 |         if commit:
 123 |             self.save()
