  52 |     def __init__(self, plain, html):
  53 |         if not isinstance(plain, str) or not isinstance(html, str):
  54 |             raise TypeError(
  55 |                 "EmailAlternativeString requires str values for both "
  56 |                 f"'plain' and 'html'; got plain={type(plain).__name__!r}, "
  57 |                 f"html={type(html).__name__!r}."
  58 |             )
  59 |         self.plain = plain
  60 |         self.html = html
