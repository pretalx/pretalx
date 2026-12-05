 446 |     def handle_task_success(self, request, result):
 447 |         super().handle_task_success(request, result)
 448 |         render_failures = result.get("render_failures", 0)
 449 |         if render_failures:
 450 |             messages.warning(
 451 |                 request,
 452 |                 str(
 453 |                     ngettext_lazy(
 454 |                         "Could not generate one email, most likely because the session has not been scheduled yet.",
 455 |                         "Could not generate {count} emails, most likely because their sessions have not been scheduled yet.",
 456 |                         render_failures,
 457 |                     )
 458 |                 ).format(count=render_failures),
 459 |             )
