  13 |     def get_queryset(self):
  14 |         qs = super().get_queryset()
  15 |         if settings.FETCH_MODE_RAISE:
  16 |             qs = qs.fetch_mode(models.FETCH_RAISE)
  17 |         return qs
