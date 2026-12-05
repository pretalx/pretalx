  86 |     @property
  87 |     def default_duration_display(self) -> str:
  88 |         if not self.default_duration:
  89 |             return ""
  90 |         label = capfirst(self._meta.get_field("default_duration").verbose_name)
  91 |         return f"{label}: {humanize_duration(self.default_duration)}"
