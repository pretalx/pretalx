 568 |     def start_async_download(self, request):
 569 |         cached_file = CachedFile(
 570 |             expires=now() + self.async_download_expiry,
 571 |             filename=self.get_async_download_filename(),
 572 |             content_type=self.get_async_download_content_type(),
 573 |         )
 574 |         cached_file.bind_to_session(request, self.async_download_salt)
 575 |         cached_file.save()
 576 |         result = self.start_async_task(cached_file)
 577 | 
 578 |         if settings.CELERY_TASK_ALWAYS_EAGER:
 579 |             cached_file.refresh_from_db()
 580 |             return self._serve_cached_file(request, cached_file)
 581 | 
 582 |         return redirect(f"{request.path}?async_id={result.id}")
