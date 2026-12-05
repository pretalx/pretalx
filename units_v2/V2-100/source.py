  11 | def get_option_count_help_text(text, min_number, max_number):
  12 |     if not min_number and not max_number:
  13 |         return text
  14 |     text = str(text) + " " if text else ""
  15 |     if min_number and max_number:
  16 |         if min_number == max_number:
  17 |             message = _("Please select exactly {count} options.").format(
  18 |                 count=min_number
  19 |             )
  20 |         else:
  21 |             message = _("Please select between {min} and {max} options.").format(
  22 |                 min=min_number, max=max_number
  23 |             )
  24 |     elif min_number:
  25 |         message = _("Please select at least {min} options.").format(min=min_number)
  26 |     else:
  27 |         message = _("Please select at most {max} options.").format(max=max_number)
  28 |     return (text + str(message)).strip()
