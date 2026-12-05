 719 |     def _check_task_progress(self, request):
 720 |         async_id = request.GET["async_id"]
 721 |         result = self._get_async_result(async_id)
 722 | 
 723 |         if result.ready():
 724 |             if result.successful():
 725 |                 self.handle_task_success(request, result.result)
 726 |                 redirect_url = self.get_task_success_url(result.result)
 727 |             else:
 728 |                 messages.error(request, self.get_task_error_message())
 729 |                 redirect_url = self.get_task_error_url()
 730 | 
 731 |             if request.headers.get("HX-Request"):
 732 |                 return htmx_redirect(redirect_url)
 733 |             return redirect(redirect_url)
 734 | 
 735 |         # Task still running -- return progress info
 736 |         context = {
 737 |             "async_id": async_id,
 738 |             "back_url": self.get_task_error_url(),
 739 |             "async_task_title": self.get_task_progress_title(),
 740 |         }
 741 |         if result.state == "PROGRESS" and isinstance(result.info, dict):
 742 |             context.update(result.info)
 743 | 
 744 |         if request.headers.get("HX-Request"):
 745 |             return render(
 746 |                 request, "orga/includes/async_progress.html#progress", context
 747 |             )
 748 |         return render(request, self.get_task_progress_template(), context)
