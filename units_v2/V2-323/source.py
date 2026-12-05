 234 |     def post(self, request, *args, **kwargs):
 235 |         user = get_object_or_404(User, code=kwargs["code"])
 236 |         state = request.POST.get("state")
 237 |         if state in (
 238 |             EmailVerificationState.VERIFIED,
 239 |             EmailVerificationState.UNVERIFIED,
 240 |         ):
 241 |             set_verification_state(user, state, actor=request.user)
 242 |             messages.success(request, phrases.base.saved)
 243 |         else:
 244 |             messages.error(request, phrases.base.error_saving_changes)
 245 |         return redirect(reverse("orga:admin.user.detail", kwargs={"code": user.code}))
