 100 | def handle_csrf_failure(request, reason=""):
 101 |     if response := _api_error_response(request, f"CSRF Failed: {reason}", 403):
 102 |         return response
 103 |     return _render_in_event_context(request, lambda: csrf.csrf_failure(request, reason))
