 587 |     def _check_task_status(self, request, async_id):
 588 |         result = self._get_async_result(async_id)
 589 |         is_ready = result.ready()
 590 |         is_successful = result.successful() if is_ready else False
 591 | 
 592 |         cached_file = None
 593 |         if is_ready and is_successful:
 594 |             if result.result:
 595 |                 try:
 596 |                     cached_file = CachedFile.objects.filter(id=result.result).first()
 597 |                 except (ValueError, ValidationError):
 598 |                     cached_file = None
 599 |             is_successful = (
 600 |                 cached_file is not None
 601 |                 and bool(cached_file.file)
 602 |                 and cached_file.allowed_for_session(request, self.async_download_salt)
 603 |             )
 604 | 
 605 |         context = {"async_id": async_id, **self.get_async_download_context()}
 606 | 
 607 |         if request.headers.get("HX-Request"):
 608 |             if is_ready:
 609 |                 if is_successful:
 610 |                     context["download_url"] = (
 611 |                         f"{request.path}?cached_file={result.result}"
 612 |                     )
 613 |                     return render(
 614 |                         request, "orga/includes/async_download.html#success", context
 615 |                     )
 616 |                 context["back_url"] = self.get_error_redirect_url()
 617 |                 return render(
 618 |                     request, "orga/includes/async_download.html#error", context
 619 |                 )
 620 |             return render(
 621 |                 request, "orga/includes/async_download.html#waiting-spinner", context
 622 |             )
 623 | 
 624 |         if is_ready:
 625 |             if is_successful:
 626 |                 return self._serve_cached_file(request, cached_file)
 627 |             messages.error(request, _("Export failed. Please try again."))
 628 |             return redirect(self.get_error_redirect_url())
 629 | 
 630 |         return render(request, self.get_async_waiting_template(), context)
