 218 |     def done(self, request, draft=False):
 219 |         self.request = request
 220 |         form = self.get_form(from_storage=True)
 221 |         form.is_valid()
 222 | 
 223 |         if access_code := getattr(request, "access_code", None):
 224 |             # Access code redemption is deferred to ``create_submission`` /
 225 |             # ``submit_draft`` so drafts do not consume codes.
 226 |             form.instance.access_code = access_code
 227 | 
 228 |         if form.instance._state.adding:
 229 |             # New proposal or new draft.
 230 |             form.instance.event = self.event
 231 |             form.instance.state = (
 232 |                 SubmissionStates.DRAFT if draft else SubmissionStates.SUBMITTED
 233 |             )
 234 |             form.save(commit=False)  # Apply default values
 235 |             submission = create_submission(
 236 |                 submission=form.instance,
 237 |                 user=request.user,
 238 |                 speakers=[request.user],
 239 |                 tags=form.cleaned_data.get("tags") or (),
 240 |                 invite_addresses=form.cleaned_data.get("additional_speaker"),
 241 |                 send_initial_mails=not draft,
 242 |             )
 243 |         else:
 244 |             submission = form.save()
 245 |             emails = form.cleaned_data.get("additional_speaker") or []
 246 |             if not draft and submission.state == SubmissionStates.DRAFT:
 247 |                 submit_draft(submission, user=request.user, invite_addresses=emails)
 248 |             else:
 249 |                 apply_invite_addresses(submission, emails, sender=request.user)
 250 | 
 251 |         if self._resources_enabled:
 252 |             formset = self.get_resource_formset(
 253 |                 submission=submission, from_storage=True
 254 |             )
 255 |             if formset and formset.is_valid():
 256 |                 for resource_form in formset.forms:
 257 |                     if resource_form.cleaned_data.get("DELETE"):
 258 |                         if resource_form.instance.pk:
 259 |                             resource_form.instance.delete()
 260 |                     elif resource_form.has_changed():
 261 |                         # Existing resources arrive bound to their pk via the
 262 |                         # hidden id field, so save() updates in place; new
 263 |                         # resources need the submission attached first.
 264 |                         resource = resource_form.save(commit=False)
 265 |                         resource.submission = submission
 266 |                         resource.save()
 267 | 
 268 |         message = _(
 269 |             "Congratulations, you’ve submitted your proposal! You can continue to make changes to it "
 270 |             "up to the submission deadline, and you will be notified of any changes or questions."
 271 |         )
 272 |         if request.user.email_verification_state == EmailVerificationState.UNVERIFIED:
 273 |             if draft:
 274 |                 message = _(
 275 |                     "Your draft has been saved. Confirm your email address to continue."
 276 |                 )
 277 |             else:
 278 |                 message = _(
 279 |                     "Congratulations, you’ve submitted your proposal! Confirm your email address to continue."
 280 |                 )
 281 |         elif draft:
 282 |             message = _(
 283 |                 "Your draft was saved. You can continue to edit it as long as the CfP is open."
 284 |             )
 285 |         messages.success(self.request, message)
 286 | 
 287 |         request.submission = submission
