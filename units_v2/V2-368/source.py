 167 |     def get_display_name(self, allow_empty=False):
 168 |         name = self.name or (self.user.name if self.user else None)
 169 |         if name or allow_empty:
 170 |             return name or ""
 171 |         return str(_("Unnamed speaker"))
