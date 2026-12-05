 319 |     def dispatch(self, request, *args, **kwargs):
 320 |         if not request.user.is_authenticated:
 321 |             return redirect(
 322 |                 build_login_redirect_url(
 323 |                     request.event, self.submission.urls.public, fragment="signup"
 324 |                 )
 325 |             )
 326 |         return super().dispatch(request, *args, **kwargs)
