  79 | def filter_recipients(to):
  80 |     """Normalize ``to`` into a list and drop empty / debug-domain addresses.
  81 | 
  82 |     Debug domains (localhost, example.org, example.com) are kept in DEBUG mode
  83 |     or when the locmem test backend is active, so dev / CI flows still observe
  84 |     the messages.
  85 |     """
  86 |     if isinstance(to, str):
  87 |         to = [to]
  88 |     to = [addr for addr in to if addr]
  89 |     if (
  90 |         not settings.DEBUG
  91 |         and settings.MAILERS.get("default", {}).get("BACKEND")
  92 |         != "django.core.mail.backends.locmem.EmailBackend"
  93 |     ):
  94 |         to = [
  95 |             addr
  96 |             for addr in to
  97 |             if not any(addr.endswith(domain) for domain in DEBUG_DOMAINS)
  98 |         ]
  99 |     return to
