  29 | def drop_sensitive_keys(data):
  30 |     if isinstance(data, dict):
  31 |         return {
  32 |             key: drop_sensitive_keys(value)
  33 |             for key, value in data.items()
  34 |             if not is_sensitive_key(key)
  35 |         }
  36 |     return data
