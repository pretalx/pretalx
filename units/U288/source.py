  83 |     def get_success_url(self, user):
  84 |         target = reverse("orga:event.list")
  85 |         if self.request.user == user:
  86 |             return self.request.session.pop("verification_next", None) or target
  87 |         return build_login_redirect_url(None, target)
