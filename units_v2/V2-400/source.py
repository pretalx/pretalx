  18 | def validate_non_independent_category_remains(category):
  19 |     if (
  20 |         not category.event.score_categories.exclude(pk=category.pk)
  21 |         .filter(is_independent=False)
  22 |         .exists()
  23 |     ):
  24 |         raise ValidationError(
  25 |             _("You need to keep at least one non-independent score category!")
  26 |         )
