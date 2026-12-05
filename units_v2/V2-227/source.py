  45 |     def get_success_url(self, user):
  46 |         target = reverse(
  47 |             "cfp:event.user.submissions", kwargs={"event": self.request.event.slug}
  48 |         )
  49 |         if self.request.user == user:
  50 |             return self.request.session.pop("verification_next", None) or target
  51 |         return build_login_redirect_url(self.request.event, target)
