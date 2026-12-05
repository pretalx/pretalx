 731 |     def delete_handler(self, request, *args, **kwargs):
 732 |         if not can_delete_track(self.object):
 733 |             messages.error(
 734 |                 request, _("This track is in use in a proposal and cannot be deleted.")
 735 |             )
 736 |             return self.delete_view(request, *args, **kwargs)
 737 |         try:
 738 |             return super().delete_handler(request, *args, **kwargs)
 739 |         except ProtectedError:  # pragma: no cover -- race fallback
 740 |             messages.error(
 741 |                 request, _("This track is in use in a proposal and cannot be deleted.")
 742 |             )
 743 |             return self.delete_view(request, *args, **kwargs)
