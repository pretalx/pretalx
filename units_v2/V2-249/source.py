  21 |     def handle(self, *args, **options):
  22 |         for address in options["email"]:
  23 |             try:
  24 |                 task_send_transient.apply(
  25 |                     kwargs={
  26 |                         "to": [address],
  27 |                         "subject": "pretalx test email",
  28 |                         "body": "This is a test email from pretalx to verify your email configuration is working correctly.",
  29 |                         "html": None,
  30 |                     }
  31 |                 )
  32 |                 self.stdout.write(self.style.SUCCESS(f"Test email sent to {address}"))
  33 |             except (OSError, smtplib.SMTPException) as e:
  34 |                 self.stderr.write(
  35 |                     self.style.ERROR(f"Failed to send test email to {address}: {e}")
  36 |                 )
