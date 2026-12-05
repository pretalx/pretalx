 615 |     def dispatch(self, request, *args, **kwargs):
 616 |         if self.has_permission() and not self.organisers.exists():
 617 |             raise PermissionDenied
 618 |         return super().dispatch(request, *args, **kwargs)
