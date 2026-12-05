 353 |     def dispatch(self, request, *args, **kwargs):
 354 |         if not self.is_generic:
 355 |             self.object = self.get_object()
 356 |         if not self.has_permission(self.get_permission_required()):
 357 |             return self.permission_denied()
 358 |         return super().dispatch(request, *args, **kwargs)
