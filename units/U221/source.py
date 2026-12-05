 328 |     def clean(self):
 329 |         cleaned_data = super().clean()
 330 | 
 331 |         selected_scores = []
 332 |         for category in self.categories:
 333 |             key = f"score_{category.id}"
 334 |             score = cleaned_data.get(key)
 335 |             if score not in ("", "-", None):
 336 |                 selected_scores.append(score)
 337 |             if score == "-":
 338 |                 cleaned_data[key] = ""
 339 | 
 340 |         try:
 341 |             validate_review_scores_present(self.event, selected_scores)
 342 |         except ValidationError as exc:
 343 |             self.add_error(None, exc)
 344 | 
 345 |         return cleaned_data
