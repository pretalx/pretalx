 228 |     @transaction.atomic
 229 |     def post(self, request, *args, **kwargs):
 230 |         event = request.event
 231 |         action = request.POST.get("action")
 232 |         if action == "activate":
 233 |             if event.is_public:
 234 |                 messages.success(request, _("This event was already live."))
 235 |             else:
 236 |                 exceptions, extra_messages = activate_event(
 237 |                     event, user=request.user, request=request
 238 |                 )
 239 |                 if exceptions:
 240 |                     messages.error(
 241 |                         request,
 242 |                         mark_safe("\n".join(render_markdown(e) for e in exceptions)),  # noqa: S308  -- render_markdown sanitises
 243 |                     )
 244 |                 else:
 245 |                     messages.success(request, _("This event is now public."))
 246 |                     for message in extra_messages:
 247 |                         messages.success(request, message)
 248 |         elif not event.is_public:
 249 |             messages.success(request, _("This event was already hidden."))
 250 |         else:
 251 |             deactivate_event(event, user=request.user)
 252 |             messages.success(request, _("This event is now hidden."))
 253 |         return redirect(event.orga_urls.base)
