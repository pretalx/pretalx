 548 |     def handle_async_download(self, request):
 549 |         cached_file_id = request.GET.get("cached_file")
 550 |         if cached_file_id:
 551 |             try:
 552 |                 cached_file = CachedFile.objects.filter(id=cached_file_id).first()
 553 |             except (ValueError, ValidationError):
 554 |                 cached_file = None
 555 |             if (
 556 |                 cached_file
 557 |                 and cached_file.file
 558 |                 and cached_file.allowed_for_session(request, self.async_download_salt)
 559 |             ):
 560 |                 return self._serve_cached_file(request, cached_file)
 561 |             messages.error(request, _("Export file not found. Please try again."))
 562 |             return redirect(self.get_error_redirect_url())
 563 |         async_id = request.GET.get("async_id")
 564 |         if async_id:
 565 |             return self._check_task_status(request, async_id)
 566 |         return self.start_async_download(request)
