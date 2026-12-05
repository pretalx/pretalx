 368 |     def get(self, request, event):
 369 |         if "async_id" not in request.GET and "cached_file" not in request.GET:
 370 |             cached_file_id = request.event.cache.get("schedule_export_cached_file")
 371 |             if cached_file_id:
 372 |                 cached_file = CachedFile.objects.filter(id=cached_file_id).first()
 373 |                 if cached_file and cached_file.file:
 374 |                     return self._serve_cached_file(request, cached_file)
 375 |                 request.event.cache.delete("schedule_export_cached_file")
 376 |         return self.handle_async_download(request)
