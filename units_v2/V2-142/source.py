 336 |     def dispatch(self, request, *args, **kwargs):
 337 |         if request.user.is_anonymous:
 338 |             return get_login_redirect(request)
 339 |         if not request.user.has_perm(
 340 |             "submission.is_speaker_submission", self.submission
 341 |         ):
 342 |             return render(request, "cfp/event/user_submission_confirm_error.html", {})
 343 |         return super().dispatch(request, *args, **kwargs)
