  55 | def is_public_and_versioned(request, event, version=None):
  56 |     version = version or request.GET.get("v") or ""
  57 |     if version == "wip":
  58 |         # We never cache the wip schedule
  59 |         return False
  60 |     # This will be either a 404, or a page only accessible to the user
  61 |     # due to their logged-in status, so we don't want to cache it.
  62 |     return is_widget_visible(None, request.event)
