 162 |     def get(self, request, *args, **kwargs):
 163 |         table_export = get_object_or_404(
 164 |             request.event.table_exports, pk=self.kwargs.get("pk")
 165 |         )
 166 |         table_class = table_export.table_class
 167 |         if not can_export(table_class, request.event, request.user):
 168 |             raise Http404
 169 |         list_url = table_class.get_list_url(request.event)
 170 |         if not list_url:
 171 |             raise Http404
 172 |         query = filters_to_querydict(table_export.filters)
 173 |         filterset = build_filterset(
 174 |             table_class, request.event, request.user, table_export.filters
 175 |         )
 176 |         if filterset:
 177 |             for table_filter in filterset.filters.values():
 178 |                 if (
 179 |                     table_filter.get_initial() is not None
 180 |                     and table_filter.param not in query
 181 |                 ):
 182 |                     query[table_filter.param] = EMPTY_VALUE
 183 |         if table_export.ordering:
 184 |             meta = table_class._meta
 185 |             query.setlist(
 186 |                 f"{meta.prefix}{meta.order_by_field}", list(table_export.ordering)
 187 |             )
 188 |         if not query:
 189 |             return redirect(list_url)
 190 |         return redirect(f"{list_url}?{query.urlencode()}")
