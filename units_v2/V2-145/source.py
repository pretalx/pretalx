  82 |     def save(self, *args, **kwargs):
  83 |         if getattr(super(), "save", None):
  84 |             instance = super().save(*args, **kwargs)
  85 |         else:
  86 |             instance = self.instance
  87 |         # ``_post_clean`` already wrote the cleaned sub-field values onto
  88 |         # the instance, but we apply them again so callers that mutate
  89 |         # ``cleaned_data`` between validation and save still see their
  90 |         # changes persisted.
  91 |         self._apply_json_subfields()
  92 |         if kwargs.get("commit", True):
  93 |             instance.save()
  94 |         return instance
