 474 |     def get_generic_title(self, instance=None):
 475 |         if instance:
 476 |             return (
 477 |                 _("Room")
 478 |                 + f" {phrases.base.quotation_open}{instance.name}{phrases.base.quotation_close}"
 479 |             )
 480 |         if self.action == "create":
 481 |             return _("New room")
 482 |         return _("Rooms")
