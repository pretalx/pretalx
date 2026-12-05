 165 |     def render(self, context):
 166 |         return self._func(**{key: context[key] for key in self._args})
