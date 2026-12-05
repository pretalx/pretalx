 126 |     def dispatch(self, request, *args, **kwargs):
 127 |         try:
 128 |             self.user = self.get_user()
 129 |         except User.DoesNotExist:
 130 |             return self.token_invalid()
 131 |         return super().dispatch(request, *args, **kwargs)
