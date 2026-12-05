  23 | def orga_events(request):
  24 |     """Add data to all template contexts."""
  25 |     context = {"settings": settings}
  26 | 
  27 |     if not request.path.startswith("/orga/"):
  28 |         return {}
  29 | 
  30 |     if not getattr(request, "user", None) or not request.user.is_authenticated:
  31 |         return context
  32 | 
  33 |     if not getattr(request, "event", None):
  34 |         context["nav_global"] = [
  35 |             entry
  36 |             for entry in collect_signal(
  37 |                 nav_global, {"sender": None, "request": request}
  38 |             )
  39 |             if entry
  40 |         ]
  41 |         return context
  42 | 
  43 |     _nav_event = []
  44 |     for _, response in nav_event.send_robust(request.event, request=request):
  45 |         _nav_event += response if (response and isinstance(response, list)) else []
  46 | 
  47 |     context["nav_event"] = _nav_event
  48 |     context["nav_settings"] = collect_signal(
  49 |         nav_event_settings, {"sender": request.event, "request": request}
  50 |     )
  51 |     context["nav_settings_expanded"] = any(
  52 |         request.path == setting["url"] for setting in context["nav_settings"]
  53 |     )
  54 |     context["html_head"] = join_html_responses(
  55 |         html_head.send_robust(request.event, request=request)
  56 |     )
  57 | 
  58 |     # A session on the custom domain is needed for privileged views (seeing
  59 |     # anything before the event is public, seeing the WIP schedule).
  60 |     if request.event.custom_domain and (
  61 |         (
  62 |             not request.event.is_public
  63 |             and request.user.has_perm("event.view_event", request.event)
  64 |         )
  65 |         or request.user.has_perm("schedule.orga_view_schedule", request.event)
  66 |     ):
  67 |         child_session_key = f"child_session_{request.event.pk}"
  68 |         child_session = request.session.get(child_session_key)
  69 |         store = SessionStore()
  70 |         if not child_session or not store.exists(child_session):
  71 |             store[f"pretalx_event_access_{request.event.pk}"] = (
  72 |                 request.session.session_key
  73 |             )
  74 |             store.create()
  75 |             context["new_session"] = store.session_key
  76 |             request.session[child_session_key] = store.session_key
  77 |         else:
  78 |             context["new_session"] = child_session
  79 | 
  80 |     context["pagination_sizes"] = [50, 100, 250]
  81 | 
  82 |     return context
