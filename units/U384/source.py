  63 | def validate_username(value):
  64 |     from pretalx.common.templatetags.rich_text import render_markdown  # noqa: PLC0415 -- thin method
  65 | 
  66 |     result = render_markdown(value)[3:-4]  # strip <p> tags
  67 |     result = html.unescape(result)  # permit single <, > etc
  68 |     if result != value:
  69 |         raise ValidationError(_("Your username must not contain HTML or other markup."))
