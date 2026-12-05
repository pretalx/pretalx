  78 |     def _prefill_initial(self, initial, *, instance):
  79 |         """Fill in defaults for fields whose value is otherwise ambiguous
  80 |         for a fresh proposal: the submission type, track, and content
  81 |         locale. Mutates ``initial`` in place."""
  82 |         if not instance or not instance.submission_type:
  83 |             access_code_type = (
  84 |                 self.access_code.submission_types.first() if self.access_code else None
  85 |             )
  86 |             initial["submission_type"] = (
  87 |                 access_code_type
  88 |                 or initial.get("submission_type")
  89 |                 or self.event.cfp.default_type
  90 |             )
  91 |         if not instance and self.access_code:
  92 |             initial["track"] = self.access_code.tracks.first()
  93 |         if not instance or not instance.content_locale:
  94 |             initial["content_locale"] = self.event.locale
