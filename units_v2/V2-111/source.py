 465 |     def clean(self):
 466 |         super().clean()
 467 |         if self.slug:
 468 |             self.slug = self.slug.lower()
 469 |         validate_event_slug_unique(
 470 |             self.slug, exclude_event=None if self._state.adding else self
 471 |         )
 472 |         if self.date_from and self.date_to and self.date_from > self.date_to:
 473 |             raise ValidationError({"date_from": phrases.orga.event_date_start_invalid})
 474 |         if self.locale and self.locales and self.locale not in self.locales:
 475 |             raise ValidationError(
 476 |                 {
 477 |                     "locale": _(
 478 |                         "Your default language needs to be one of your active languages."
 479 |                     )
 480 |                 }
 481 |             )
