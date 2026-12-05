  10 | @register.filter
  11 | def times(text: str):
  12 |     """Add a tag that really really really could be a standard tag."""
  13 |     if text is None:
  14 |         return ""
  15 |     str_text = str(text)
  16 |     if str_text == "1":
  17 |         return _("once")
  18 |     if str_text == "2":
  19 |         return _("twice")
  20 |     return _("{number} times").format(number=str_text)
