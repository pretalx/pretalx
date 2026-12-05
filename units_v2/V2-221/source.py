 200 |     @extend_schema(
 201 |         summary="Get Exporter Content",
 202 |         description="Retrieve the content of a specific schedule exporter by name. Requires 'action' permissions.",
 203 |         parameters=[
 204 |             OpenApiParameter(
 205 |                 name="name",
 206 |                 type=str,
 207 |                 location=OpenApiParameter.PATH,
 208 |                 required=True,
 209 |                 description="The name of the exporter.",
 210 |             ),
 211 |             OpenApiParameter(
 212 |                 name="lang",
 213 |                 type=str,
 214 |                 location=OpenApiParameter.QUERY,
 215 |                 required=False,
 216 |                 description="Language code for the export content.",
 217 |             ),
 218 |         ],
 219 |         responses={
 220 |             200: OpenApiResponse(description="Format depends on the chosen exporter."),
 221 |             404: OpenApiResponse(description="Exporter or schedule not found."),
 222 |         },
 223 |     )
 224 |     @action(detail=True, methods=["get"], url_path="exporters/(?P<name>[^/]+)")
 225 |     def get_exporter(self, request, event, pk=None, name=None):
 226 |         schedule = self.get_object()
 227 |         response = get_schedule_exporter_content(request, name, schedule)
 228 |         if not response:
 229 |             raise Http404
 230 |         return response
