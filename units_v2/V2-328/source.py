 651 |     def delete_handler(self, request, *args, **kwargs):
 652 |         if not can_delete_submission_type(self.object):
 653 |             messages.error(
 654 |                 request,
 655 |                 _("This session type is in use in a proposal and cannot be deleted."),
 656 |             )
 657 |             return self.delete_view(request, *args, **kwargs)
 658 |         try:
 659 |             return super().delete_handler(request, *args, **kwargs)
 660 |         except ProtectedError:  # pragma: no cover -- race fallback
 661 |             messages.error(
 662 |                 request,
 663 |                 _("This session type is in use in a proposal and cannot be deleted."),
 664 |             )
 665 |             return self.delete_view(request, *args, **kwargs)
