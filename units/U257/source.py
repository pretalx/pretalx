  65 | def version_prefix(request, event, version=None):
  66 |     """On non-versioned pages, we want cache-invalidation on schedule
  67 |     release.
  68 |     """
  69 |     if not version and request.event.current_schedule:
  70 |         return request.event.current_schedule.version
  71 |     return version
