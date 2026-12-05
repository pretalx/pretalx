 105 |     @cached_property
 106 |     def detail_url(self) -> str:
 107 |         if self.event:
 108 |             return reverse(
 109 |                 "orga:event.history.detail",
 110 |                 kwargs={"event": self.event.slug, "pk": self.pk},
 111 |             )
 112 |         return reverse("orga:admin.log.detail", kwargs={"pk": self.pk})
