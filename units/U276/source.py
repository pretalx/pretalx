 106 | def error_view(status_code):
 107 |     # The /400, /403, /404, /500 URLs exist so that the error pages can be
 108 |     # previewed and tested.
 109 |     if status_code == 4031:
 110 |         return handle_csrf_failure
 111 |     if status_code == 500:
 112 |         return handle_500
 113 |     handlers = {
 114 |         400: (handle_400, SuspiciousOperation()),
 115 |         403: (handle_403, PermissionDenied()),
 116 |         404: (handle_404, Http404()),
 117 |     }
 118 |     handler, exception = handlers[status_code]
 119 | 
 120 |     def error_view_function(request, *args, **kwargs):
 121 |         return handler(request, exception=exception)
 122 | 
 123 |     return error_view_function
