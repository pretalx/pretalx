 250 |     def post(self, request, *args, **kwargs):
 251 |         mails = self.queryset
 252 |         mail_count = len(mails)
 253 |         if not mails:
 254 |             messages.error(
 255 |                 request,
 256 |                 _(
 257 |                     "This email either does not exist or cannot be discarded because it was sent already."
 258 |                 ),
 259 |             )
 260 |             return redirect(self.action_back_url)
 261 |         for mail in mails:
 262 |             mail.log_action("pretalx.mail.delete", person=self.request.user, orga=True)
 263 |             mail.delete()
 264 | 
 265 |         messages.success(
 266 |             request,
 267 |             str(
 268 |                 ngettext_lazy(
 269 |                     "The email has been discarded.",
 270 |                     "{count} emails have been discarded.",
 271 |                     mail_count,
 272 |                 )
 273 |             ).format(count=mail_count),
 274 |         )
 275 | 
 276 |         return redirect(self.action_back_url)
