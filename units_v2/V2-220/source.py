 118 |     @extend_schema(
 119 |         summary="Get schedule URL by version",
 120 |         description="This endpoint returns a plain string URL for a specific schedule using its version name (e.g., '1.0', 'My Release') instead of its numeric ID. You have to pass either a version or request the latest version. Returns an empty string if the schedule is not found or not accessible.",
 121 |         parameters=[
 122 |             OpenApiParameter(
 123 |                 name="latest",
 124 |                 type=bool,
 125 |                 location=OpenApiParameter.QUERY,
 126 |                 required=False,
 127 |                 description="Pass this parameter to get the URL for the current schedule.",
 128 |             ),
 129 |             OpenApiParameter(
 130 |                 name="version",
 131 |                 type=str,
 132 |                 location=OpenApiParameter.QUERY,
 133 |                 required=False,
 134 |                 description="The version string/name of the schedule (e.g., '1.0', 'Final Version').",
 135 |             ),
 136 |         ],
 137 |         responses={
 138 |             200: OpenApiResponse(description="Returns a plain text URL"),
 139 |             404: OpenApiResponse(description="Schedule not found or not accessible"),
 140 |         },
 141 |     )
 142 |     @action(detail=False, url_path="by-version")
 143 |     def redirect_version(self, request, event):
 144 |         version = (
 145 |             "latest"
 146 |             if request.query_params.get("latest")
 147 |             else request.query_params.get("version")
 148 |         )
 149 |         schedule = get_schedule(self.event, version)
 150 |         if not schedule or not self.has_perm("view", schedule):
 151 |             raise Http404
 152 |         redirect_url = reverse(
 153 |             "api:schedule-detail", kwargs={"event": event, "pk": schedule.pk}
 154 |         )
 155 |         full_url = request.build_absolute_uri(redirect_url)
 156 |         return HttpResponse(full_url, content_type="text/plain")
