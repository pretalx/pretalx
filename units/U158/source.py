  48 | @register.filter()
  49 | def datetimerange(start: datetime, end: datetime):
  50 |     if not start and not end:
  51 |         return ""
  52 |     if not end:
  53 |         return render_time(start, "SHORT_DATETIME_FORMAT")
  54 |     tz = get_current_timezone()
  55 |     start = start.astimezone(tz)
  56 |     end = end.astimezone(tz)
  57 |     if start.year == end.year and start.month == end.month and start.day == end.day:
  58 |         start_format = format_html(
  59 |             "{} {}",
  60 |             date_filter(start, "SHORT_DATE_FORMAT"),
  61 |             render_time(start, "TIME_FORMAT"),
  62 |         )
  63 |         end_format = render_time(end, "TIME_FORMAT")
  64 |         separator = "–"
  65 |     else:
  66 |         start_format = render_time(start, "SHORT_DATETIME_FORMAT")
  67 |         end_format = render_time(end, "SHORT_DATETIME_FORMAT")
  68 |         separator = " – "
  69 |     return format_html(
  70 |         '<span class="timerange-block">{}{}{}</span>',
  71 |         start_format,
  72 |         separator,
  73 |         end_format,
  74 |     )
