 164 |     def single_send(self, request):
 165 |         try:
 166 |             mail = self.request.event.queued_mails.get(pk=self.kwargs.get("pk"))
 167 |         except QueuedMail.DoesNotExist:
 168 |             messages.error(
 169 |                 request,
 170 |                 _(
 171 |                     "This email either does not exist or cannot be sent because it was sent already."
 172 |                 ),
 173 |             )
 174 |             return redirect(self.request.event.orga_urls.outbox)
 175 |         if mail.state != QueuedMailStates.DRAFT:
 176 |             messages.error(request, _("This email had been sent already."))
 177 |         else:
 178 |             errors = get_send_mail_exceptions(request)
 179 |             if errors:
 180 |                 for error in errors:
 181 |                     messages.error(request, error)
 182 |                 return redirect(self.request.event.orga_urls.outbox)
 183 |             send_draft(mail, requestor=self.request.user)
 184 |             if request.headers.get("HX-Request"):
 185 |                 response = HttpResponse(status=200)
 186 |                 response["HX-Trigger"] = "updateSidebarCount"
 187 |                 return response
 188 |             messages.success(request, _("The email has been sent."))
 189 |         return redirect(self.request.event.orga_urls.outbox)
