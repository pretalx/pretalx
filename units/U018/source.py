  85 | def get_mail_context(*, safe_extra_context=None, **kwargs):
  86 |     """Resolve registered mail placeholders satisfied by ``kwargs`` and return
  87 |     them as a :class:`MailContext`, merged with ``safe_extra_context``.
  88 |     ``safe_extra_context`` values must be pre-sanitised. Only ``SafeString``,
  89 |     ``EmailAlternativeString``, ``UrlString``, and numeric types are permitted."""
  90 |     _validate_safe_extra_context(safe_extra_context)
  91 |     if safe_extra_context:
  92 |         safe_extra_context = {
  93 |             key: (
  94 |                 mark_safe(value.full())  # noqa: S308  -- urlman-built internal URL
  95 |                 if isinstance(value, UrlString)
  96 |                 else value
  97 |             )
  98 |             for key, value in safe_extra_context.items()
  99 |         }
 100 |     kwargs = {key: value for key, value in kwargs.items() if value is not None}
 101 |     event = kwargs.get("event")
 102 |     if "submission" in kwargs and "slot" not in kwargs:
 103 |         slot = kwargs["submission"].slot
 104 |         if slot and slot.start and slot.room:
 105 |             kwargs["slot"] = kwargs["submission"].slot
 106 |     degrade_account_links = "user" in kwargs and not recipient_account(kwargs["user"])
 107 |     registered = {}
 108 |     values = {}
 109 |     for _recv, placeholders in register_mail_placeholders.send(sender=event):
 110 |         placeholder_list = (
 111 |             placeholders if isinstance(placeholders, (list, tuple)) else [placeholders]
 112 |         )
 113 |         for placeholder in placeholder_list:
 114 |             if all(required in kwargs for required in placeholder.required_context):
 115 |                 if placeholder.account_required and degrade_account_links:
 116 |                     values[placeholder.identifier] = ""
 117 |                 else:
 118 |                     registered[placeholder.identifier] = placeholder
 119 |     if safe_extra_context:
 120 |         values.update(safe_extra_context)
 121 |     return MailContext(context_args=kwargs, placeholders=registered, values=values)
