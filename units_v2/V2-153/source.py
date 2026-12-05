  58 |     @staticmethod
  59 |     def build_absolute_url(file_field, request):
  60 |         """Return an absolute URL for a FileField value, or None if unavailable."""
  61 |         if not file_field:
  62 |             return None
  63 |         try:
  64 |             url = file_field.url
  65 |         except (AttributeError, ValueError):
  66 |             return None
  67 |         if request is None:
  68 |             return None
  69 |         return request.build_absolute_uri(url)
