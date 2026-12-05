 204 |     def get_initials(self) -> str:
 205 |         return "".join(part[0] for part in self.get_display_name().split()[:2]).upper()
