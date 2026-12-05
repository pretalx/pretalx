 230 |     def id_for_label(self, id_):
 231 |         first = next(
 232 |             (
 233 |                 position
 234 |                 for position, locale in enumerate(self.locales)
 235 |                 if locale in self.enabled_locales
 236 |             ),
 237 |             None,
 238 |         )
 239 |         if not id_ or first is None:
 240 |             return ""
 241 |         return f"{id_}_{first}"
