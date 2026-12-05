  69 |     def post(self, request, *args, **kwargs):
  70 |         if not settings.ADMINS:
  71 |             messages.error(
  72 |                 request,
  73 |                 _(
  74 |                     "No administrator email addresses are configured. "
  75 |                     "Please set the 'email' option in the [logging] section of your configuration."
  76 |                 ),
  77 |             )
  78 |             return redirect(reverse("orga:admin.dashboard"))
  79 | 
  80 |         admin_emails = list(settings.ADMINS)
  81 | 
  82 |         try:
  83 |             task_send_transient.apply(
  84 |                 kwargs={
  85 |                     "to": admin_emails,
  86 |                     "subject": str(_("pretalx test email")),
  87 |                     "body": str(
  88 |                         _(
  89 |                             "This is a test email from pretalx to verify your system email configuration is working correctly."
  90 |                         )
  91 |                     ),
  92 |                     "html": None,
  93 |                 }
  94 |             )
  95 |             messages.success(
  96 |                 request,
  97 |                 _("Test email sent successfully to: {emails}").format(
  98 |                     emails=", ".join(admin_emails)
  99 |                 ),
 100 |             )
 101 |         except (OSError, smtplib.SMTPException) as e:
 102 |             messages.error(
 103 |                 request, _("Failed to send test email: {error}").format(error=str(e))
 104 |             )
 105 | 
 106 |         return redirect(reverse("orga:admin.dashboard"))
