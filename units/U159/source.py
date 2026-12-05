  37 | def daterange_es(date_from, date_to):
  38 |     if (
  39 |         date_from.year == date_to.year
  40 |         and date_from.month == date_to.month
  41 |         and date_from.day == date_to.day
  42 |     ):
  43 |         return "{}".format(_date(date_from, "DATE_FORMAT"))
  44 |     if date_from.year == date_to.year and date_from.month == date_to.month:
  45 |         return "{} - {} de {} de {}".format(
  46 |             _date(date_from, "j"),
  47 |             _date(date_to, "j"),
  48 |             _date(date_to, "F"),
  49 |             _date(date_to, "Y"),
  50 |         )
  51 |     if date_from.year == date_to.year:
  52 |         return "{} de {} - {} de {} de {}".format(
  53 |             _date(date_from, "j"),
  54 |             _date(date_from, "F"),
  55 |             _date(date_to, "j"),
  56 |             _date(date_to, "F"),
  57 |             _date(date_to, "Y"),
  58 |         )
  59 |     return ""
