  96 |     def get_unversioned_serializer_class(self):
  97 |         if self.request.method not in SAFE_METHODS:
  98 |             return ReviewWriteSerializer
  99 |         return ReviewSerializer
