 198 | def delivery_text(mail):
 199 |     """Build the full plain-text payload of ``mail`` for SMTP delivery:
 200 |     the text body with the event signature appended."""
 201 |     event = mail.event
 202 |     if not event or not event.mail_settings["signature"]:
 203 |         return mail.text
 204 |     sig = event.mail_settings["signature"]
 205 |     if not sig.strip().startswith("-- "):
 206 |         sig = f"-- \n{sig}"
 207 |     return f"{mail.text}\n{sig}"
