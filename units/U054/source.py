  80 |     @transaction.atomic
  81 |     def post(self, request, *args, **kwargs):
  82 |         if request.POST.get("form") == "cancel_email_change":
  83 |             cancel_email_change(request.user)
  84 |             messages.success(request, phrases.base.email_change_cancelled)
  85 |         elif self.login_form.is_bound and self.login_form.is_valid():
  86 |             self.login_form.save()
  87 |             messages.success(request, phrases.base.saved)
  88 |             if self.login_form.email_change_requested:
  89 |                 messages.info(
  90 |                     request,
  91 |                     phrases.base.email_confirmation_sent
  92 |                     % {"email": self.login_form.cleaned_data["email"]},
  93 |                 )
  94 |         elif self.profile_form.is_bound and self.profile_form.is_valid():
  95 |             self.profile_form.save()
  96 |             messages.success(request, phrases.base.saved)
  97 |             request.user.log_action("pretalx.user.profile.update")
  98 |         elif (
  99 |             self.token_form.is_bound
 100 |             and is_any_organiser(request.user, None)
 101 |             and self.token_form.is_valid()
 102 |         ):
 103 |             token = self.token_form.save()
 104 |             messages.info(
 105 |                 request,
 106 |                 _(
 107 |                     "This is your new API token. Please make sure to save it, as it will not be shown again:"
 108 |                 )
 109 |                 + f" {token.token}",
 110 |             )
 111 |             token.log_action(
 112 |                 "pretalx.user.token.create", person=request.user, data=token.serialize()
 113 |             )
 114 |         elif token_id := request.POST.get("tokenupgrade"):
 115 |             token = request.user.api_tokens.filter(pk=token_id).first()
 116 |             if token:
 117 |                 upgrade_token(token)
 118 |                 messages.success(request, _("The API token has been upgraded."))
 119 |         elif token_id := request.POST.get("revoke"):
 120 |             with scopes_disabled():
 121 |                 token = request.user.api_tokens.filter(pk=token_id).first()
 122 |             if token:
 123 |                 revoke_token(token)
 124 |                 messages.success(request, _("The API token was revoked."))
 125 |         else:
 126 |             messages.error(self.request, phrases.base.error_saving_changes)
 127 |             return self.get(request, *args, **kwargs)
 128 |         return redirect(self.get_success_url())
