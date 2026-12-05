  62 |     def get_unversioned_serializer_class(self):
  63 |         if self.request.method not in SAFE_METHODS or self.has_perm("update"):
  64 |             return RoomOrgaSerializer
  65 |         return RoomSerializer
