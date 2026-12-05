 226 |     def format_value(self, value):
 227 |         if isinstance(value, (list, tuple, set)):
 228 |             delimiter = LIST_DELIMITERS.get(self.options.get("list_delimiter"), "\n")
 229 |             entries = (
 230 |                 str(_("Yes") if entry else _("No"))
 231 |                 if isinstance(entry, bool)
 232 |                 else self.format_value(entry)
 233 |                 for entry in value
 234 |             )
 235 |             return delimiter.join(
 236 |                 "" if entry is None else str(entry) for entry in entries
 237 |             )
 238 |         if isinstance(value, dt.datetime):
 239 |             value = _localize_datetime(value)
 240 |         if isinstance(value, dt.date) and value.year < 1900:
 241 |             # Excel cannot show dates before 1900 and renders them as ###.
 242 |             return value.isoformat()
 243 |         if value is None or isinstance(
 244 |             value, (bool, int, float, Decimal, dt.date, dt.time)
 245 |         ):
 246 |             return value
 247 |         return str(value)
