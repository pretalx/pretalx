  17 | @scopes_disabled()
  18 | def shortlink_view(request, code, *args, **kwargs):
  19 |     with suppress(Submission.DoesNotExist):
  20 |         submission = Submission.objects.select_related("event").get(code=code)
  21 |         if request.user.has_perm("submission.orga_list_submission", submission):
  22 |             return HttpResponseRedirect(submission.orga_urls.base)
  23 |         if request.user.has_perm("submission.view_public_submission", submission):
  24 |             return HttpResponseRedirect(submission.urls.public)
  25 |     speakers = (
  26 |         SpeakerProfile.objects.filter(code=code)
  27 |         .select_related("event", "user")
  28 |         .order_by("-created")
  29 |     )
  30 |     for speaker in speakers:
  31 |         if speaker.user and request.user.has_perm(
  32 |             "person.administrator_user", speaker.user
  33 |         ):
  34 |             return HttpResponseRedirect(speaker.user.orga_urls.admin)
  35 |         if request.user.has_perm("person.orga_list_speakerprofile", speaker):
  36 |             return HttpResponseRedirect(speaker.orga_urls.base)
  37 |         if speaker.user == request.user:
  38 |             return HttpResponseRedirect(speaker.event.urls.user)
  39 |     for speaker in speakers:
  40 |         if request.user.has_perm("person.view_speakerprofile", speaker):
  41 |             return HttpResponseRedirect(speaker.urls.public)
  42 |     with suppress(User.DoesNotExist):
  43 |         user = User.objects.get(code=code)
  44 |         if request.user.has_perm("person.administrator_user", user):
  45 |             return HttpResponseRedirect(user.orga_urls.admin)
  46 |     raise Http404
