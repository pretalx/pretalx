 475 |     def post(self, request, *args, **kwargs):
 476 |         if not request.user.has_perm("submission.update_submission", self.object):
 477 |             raise Http404
 478 |         return super().post(request, *args, **kwargs)
