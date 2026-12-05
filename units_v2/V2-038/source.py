 253 |     @transaction.atomic
 254 |     def form_valid(self, form):
 255 |         pending = form.cleaned_data.get("pending")
 256 |         if self._target == self.object.state:
 257 |             if pending:
 258 |                 messages.info(
 259 |                     self.request,
 260 |                     _(
 261 |                         "This proposal is already in the selected state, so it cannot also be set as its pending state."
 262 |                     ),
 263 |                 )
 264 |                 return redirect(self.get_success_url())
 265 |             if not self.object.pending_state:
 266 |                 return redirect(self.get_success_url())
 267 | 
 268 |         current = self.object.state
 269 |         try:
 270 |             self.do(pending=pending)
 271 |         except SubmissionError as e:
 272 |             messages.error(self.request, str(e))
 273 |             return redirect(self.get_success_url())
 274 | 
 275 |         if pending:
 276 |             return redirect(self.get_success_url())
 277 | 
 278 |         check_mail_template = {
 279 |             (
 280 |                 SubmissionStates.ACCEPTED,
 281 |                 SubmissionStates.REJECTED,
 282 |             ): mail_template_by_role(
 283 |                 self.request.event, MailTemplateRoles.SUBMISSION_ACCEPT
 284 |             ),
 285 |             (
 286 |                 SubmissionStates.REJECTED,
 287 |                 SubmissionStates.ACCEPTED,
 288 |             ): mail_template_by_role(
 289 |                 self.request.event, MailTemplateRoles.SUBMISSION_REJECT
 290 |             ),
 291 |         }
 292 |         if template := check_mail_template.get((current, self.object.state)):
 293 |             pending_emails = self.request.event.queued_mails.filter(
 294 |                 template=template,
 295 |                 state=QueuedMailStates.DRAFT,
 296 |                 to_speakers__in=self.object.speakers.all(),
 297 |             )
 298 |             if pending_emails.exists():
 299 |                 messages.warning(
 300 |                     self.request,
 301 |                     _(
 302 |                         "There may be pending emails for this proposal that are now incorrect or outdated."
 303 |                     ),
 304 |                 )
 305 |         return redirect(self.get_success_url())
