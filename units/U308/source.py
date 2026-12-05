  60 |     def clean(self):
  61 |         super().clean()
  62 |         if self.is_independent and not self._state.adding:
  63 |             # The remaining-non-independent check only matters when an existing
  64 |             # category is being flipped to independent.
  65 |             validate_non_independent_category_remains(self)
