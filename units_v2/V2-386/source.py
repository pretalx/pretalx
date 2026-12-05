 336 |     @cached_property
 337 |     def icon_url(self):
 338 |         if self.show_icon:
 339 |             return reverse(
 340 |                 "api:question-icon", kwargs={"event": self.event.slug, "pk": self.pk}
 341 |             )
