 158 |     @extend_schema(
 159 |         summary="Release a new schedule version",
 160 |         description="Freezes the current Work-in-Progress (WIP) schedule, creating a new named version. This makes the WIP schedule available under the given version name and creates a new empty WIP schedule.",
 161 |         request=ScheduleReleaseSerializer,
 162 |         responses={
 163 |             201: OpenApiResponse(
 164 |                 description="Schedule released successfully.",
 165 |                 response=ScheduleSerializer,
 166 |             ),
 167 |             400: OpenApiResponse(
 168 |                 description="Invalid data provided (e.g., version name already exists)."
 169 |             ),
 170 |             403: OpenApiResponse(description="Permission denied."),
 171 |         },
 172 |     )
 173 |     @action(detail=False, methods=["POST"])
 174 |     def release(self, request, event):
 175 |         wip_schedule = request.event.wip_schedule
 176 |         serializer = self.get_serializer(instance=wip_schedule, data=request.data)
 177 |         serializer.is_valid(raise_exception=True)
 178 | 
 179 |         version_name = serializer.validated_data.get("version")
 180 |         comment = serializer.validated_data.get("comment")
 181 | 
 182 |         try:
 183 |             schedule, _new_wip = freeze_schedule(
 184 |                 wip_schedule,
 185 |                 name=version_name,
 186 |                 user=request.user,
 187 |                 notify_speakers=False,
 188 |                 comment=comment,
 189 |             )
 190 |         except ScheduleReleaseError as exc:
 191 |             raise ValidationError(
 192 |                 {"version": [_("This schedule version was already released.")]}
 193 |             ) from exc
 194 | 
 195 |         response_serializer = ScheduleSerializer(
 196 |             schedule, context=self.get_serializer_context()
 197 |         )
 198 |         return Response(response_serializer.data, status=status.HTTP_201_CREATED)
