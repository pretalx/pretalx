  24 | def assert_rendered(subject, text, text_html):
  25 |     """Construction-time guard: ``subject`` / ``text`` must be
  26 |     ``FormattedString`` (from :func:`format_map`) or ``SafeString``
  27 |     (from :func:`mark_safe`); ``text_html`` may also be ``None``. Markers
  28 |     do not survive the DB round-trip, so the persisted send path
  29 |     (``send_draft``) cannot re-validate."""
  30 |     for name, value, accept_none in (
  31 |         ("subject", subject, False),
  32 |         ("text", text, False),
  33 |         ("text_html", text_html, True),
  34 |     ):
  35 |         if accept_none and value is None:
  36 |             continue
  37 |         if not isinstance(value, (FormattedString, SafeString)):
  38 |             optional = " or None" if accept_none else ""
  39 |             raise TypeError(
  40 |                 f"Mail {name} must be a FormattedString or SafeString{optional}, "
  41 |                 f"got {type(value).__name__}."
  42 |             )
