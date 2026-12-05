 384 |     def dispatch(self, request, *args, **kwargs):
 385 |         response = super().dispatch(request, *args, **kwargs)
 386 |         if not self.use_confirm_dialog:
 387 |             return response
 388 |         if 300 <= response.status_code < 400 and response.headers.get("Location"):
 389 |             return htmx_redirect(response.headers["Location"])
 390 |         if self._apply_dialog_templates(response):
 391 |             # Signal that this is a HTMX response (ie no page body, only content)
 392 |             response["Pretalx-Dialog"] = "1"
 393 |         return response
