 169 |     def format_value(self, value):
 170 |         if isinstance(value, LazyI18nString):
 171 |             return str(value) if self.locale else value
 172 |         if isinstance(value, (list, tuple, set)):
 173 |             return [self.format_value(entry) for entry in value]
 174 |         if isinstance(value, dt.datetime):
 175 |             return _localize_datetime(value).isoformat()
 176 |         if isinstance(value, (dt.date, dt.time)):
 177 |             return value.isoformat()
 178 |         if isinstance(value, Decimal):
 179 |             return str(value)
 180 |         if value is None or isinstance(value, (bool, int, float, str, dict)):
 181 |             return value
 182 |         return str(value)
