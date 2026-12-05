 721 |     def get_generic_title(self, instance=None):
 722 |         if instance:
 723 |             return (
 724 |                 phrases.submission.track
 725 |                 + f" {phrases.base.quotation_open}{instance.name}{phrases.base.quotation_close}"
 726 |             )
 727 |         if self.action == "create":
 728 |             return _("New track")
 729 |         return _("Tracks")
