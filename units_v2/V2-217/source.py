 124 |     @extend_schema(
 125 |         summary="Object changelog",
 126 |         description="Changelog entries related to this object.",
 127 |         responses=ActivityLogSerializer(many=True),
 128 |     )
 129 |     @action(detail=True, methods=["GET"], url_path="log")
 130 |     def log(self, request, **kwargs):
 131 |         """Return log entries for this object."""
 132 |         if request.user.is_anonymous or not request.user.has_perm(
 133 |             self.log_permission, self.event
 134 |         ):
 135 |             raise exceptions.PermissionDenied
 136 |         obj = self.get_object()
 137 |         logs = obj.logged_actions().select_related("person", "event")
 138 |         page = self.paginate_queryset(logs)
 139 |         serializer = ActivityLogSerializer(
 140 |             page, many=True, context=self.get_serializer_context()
 141 |         )
 142 |         return self.get_paginated_response(serializer.data)
