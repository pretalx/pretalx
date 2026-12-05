 339 |     def post(self, request, event):
 340 |         cached_file_id = request.event.cache.get("schedule_export_cached_file")
 341 |         if cached_file_id:
 342 |             CachedFile.objects.filter(id=cached_file_id).delete()
 343 |             request.event.cache.delete("schedule_export_cached_file")
 344 |         return redirect(request.event.orga_urls.html_export_download)
