 340 |     def permission_denied(self):
 341 |         if (
 342 |             getattr(self.request, "event", None)
 343 |             and self.request.user.is_anonymous
 344 |             and "cfp" in self.request.resolver_match.namespaces
 345 |         ):
 346 |             return get_login_redirect(self.request)
 347 |         raise Http404
