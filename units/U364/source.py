  63 |     def __init__(self, *args, **kwargs):
  64 |         super().__init__(*args, **kwargs)
  65 |         self.exclude = list(self.exclude)
  66 |         if not self.event.has_active_tracks:
  67 |             self.exclude.append("limit_tracks")
