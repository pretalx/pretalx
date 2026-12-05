 461 |     def get_form_kwargs(self):
 462 |         kwargs = super().get_form_kwargs()
 463 |         kwargs["event"] = self.request.event
 464 |         initial = kwargs.get("initial", {})
 465 |         if "template" in self.request.GET:
 466 |             template = MailTemplate.objects.filter(
 467 |                 pk=self.request.GET.get("template")
 468 |             ).first()
 469 |             if template:
 470 |                 initial["subject"] = template.subject
 471 |                 initial["text"] = template.text
 472 |                 initial["reply_to"] = template.reply_to
 473 |                 initial["bcc"] = template.bcc
 474 |         for key in self.form_class.base_fields:
 475 |             if key in self.request.GET:
 476 |                 initial[key] = self.request.GET.get(key)
 477 |         kwargs["initial"] = initial
 478 | 
 479 |         errors = get_send_mail_exceptions(self.request)
 480 |         kwargs["may_skip_queue"] = not bool(errors)
 481 |         return kwargs
