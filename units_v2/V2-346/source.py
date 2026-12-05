 336 |     def get_context_data(self, **kwargs):
 337 |         context = super().get_context_data(**kwargs)
 338 |         if self.request.user.is_administrator and (
 339 |             organiser := getattr(self.request, "organiser", None)
 340 |         ):
 341 |             context["submit_buttons_extra"] = [delete_link(organiser.orga_urls.delete)]
 342 |         context["submit_buttons"] = [Button()]
 343 |         return context
