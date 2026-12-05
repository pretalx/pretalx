 634 |     @staticmethod
 635 |     def post(request, event):
 636 |         if request.POST.get("really"):
 637 |             deactivate_user(request.user)
 638 |             logout(request)
 639 |             messages.success(request, _("Your account has now been deleted."))
 640 |             return redirect(request.event.urls.base)
 641 |         messages.error(request, _("Are you really sure? Please tick the box"))
 642 |         return redirect(request.event.urls.user + "?really")
