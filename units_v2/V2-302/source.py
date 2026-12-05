 202 | def deliver_payload(
 203 |     *,
 204 |     event,
 205 |     to,
 206 |     subject,
 207 |     body,
 208 |     html,
 209 |     reply_to=None,
 210 |     cc=None,
 211 |     bcc=None,
 212 |     attachments=None,
 213 | ):
 214 |     """Synchronously deliver a fully-rendered payload over SMTP.
 215 | 
 216 |     ``to`` may be a string or list. After debug-domain filtering an
 217 |     empty list is a successful no-op. Routes through ``event``'s SMTP
 218 |     backend, or the global one when ``event`` is ``None``.
 219 | 
 220 |     Raises whatever the SMTP backend raises; the caller decides whether
 221 |     to retry or mark a row failed.
 222 |     """
 223 |     to = filter_recipients(to)
 224 |     if not to:
 225 |         return
 226 |     sender, reply_to, backend = resolve_envelope(event, reply_to)
 227 |     email = build_message(
 228 |         to=to,
 229 |         subject=subject,
 230 |         body=body,
 231 |         html=html,
 232 |         reply_to=reply_to,
 233 |         sender=sender,
 234 |         cc=cc,
 235 |         bcc=bcc,
 236 |         attachments=attachments,
 237 |     )
 238 |     backend.send_messages([email])
