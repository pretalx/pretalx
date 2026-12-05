 406 | def _locale_choices(bound):
 407 |     counts = submission_field_counts(_scoped_submissions(bound), "content_locale")
 408 |     return [
 409 |         FilterChoice(code, name, count=counts.get(code, 0))
 410 |         for code, name in bound.event.named_content_locales
 411 |     ]
