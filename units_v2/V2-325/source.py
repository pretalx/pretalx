 100 |     def get_success_url(self):
 101 |         if getattr(self.request, "event", None):
 102 |             return reverse(
 103 |                 "orga:event.login", kwargs={"event": self.request.event.slug}
 104 |             )
 105 |         return reverse("orga:login")
