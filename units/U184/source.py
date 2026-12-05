 163 |     def _get_ordering(self):
 164 |         if self.is_bound and "ordering" in self.data:
 165 |             ordering = self.data.getlist("ordering")
 166 |         elif self.instance.pk:
 167 |             ordering = list(self.instance.ordering or [])
 168 |         else:
 169 |             ordering = list(self.initial.get("ordering") or [])
 170 |         return self.table.resolve_ordering(ordering)
