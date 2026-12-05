 136 |     def format_value(self, value):
 137 |         if value is None:
 138 |             return ""
 139 |         if isinstance(value, bool):
 140 |             return str(_("Yes") if value else _("No"))
 141 |         if isinstance(value, (list, tuple, set)):
 142 |             delimiter = LIST_DELIMITERS.get(self.options.get("list_delimiter"), "\n")
 143 |             return delimiter.join(self.format_value(entry) for entry in value)
 144 |         if isinstance(value, dt.datetime):
 145 |             return _localize_datetime(value).isoformat()
 146 |         if isinstance(value, (dt.date, dt.time)):
 147 |             return value.isoformat()
 148 |         return str(value)
