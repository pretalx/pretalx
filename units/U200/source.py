  31 | def validate_option_count(value, min_number, max_number):
  32 |     count = len(set(value)) if value else 0
  33 |     if (min_number and min_number > count) or (max_number and max_number < count):
  34 |         error_message = get_option_count_help_text("", min_number, max_number)
  35 |         error_message += " " + str(_("You selected {count} options.")).format(
  36 |             count=count
  37 |         )
  38 |         raise ValidationError(error_message)
