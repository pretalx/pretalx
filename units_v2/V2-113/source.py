  72 |     def clean(self):
  73 |         super().clean()
  74 |         if not self.slug:
  75 |             return
  76 |         self.slug = self.slug.lower()
  77 |         qs = Organiser.objects.filter(slug__iexact=self.slug)
  78 |         if not self._state.adding:
  79 |             qs = qs.exclude(pk=self.pk)
  80 |         if qs.exists():
  81 |             raise ValidationError(
  82 |                 {"slug": self.unique_error_message(Organiser, ["slug"])}
  83 |             )
