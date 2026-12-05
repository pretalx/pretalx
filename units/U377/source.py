 300 |     def _build_row(self, submission, form, state="initial"):
 301 |         return {
 302 |             "submission": submission,
 303 |             "form": form,
 304 |             "score_fields": [
 305 |                 form.get_score_field(category) for category in self.categories
 306 |             ],
 307 |             "state": state,
 308 |         }
