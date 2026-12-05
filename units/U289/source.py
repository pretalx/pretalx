 279 |     def get_generic_title(self, instance=None):
 280 |         if instance:
 281 |             return (
 282 |                 _("Custom field")
 283 |                 + f" {phrases.base.quotation_open}{instance.question}{phrases.base.quotation_close}"
 284 |             )
 285 |         if self.action == "create":
 286 |             return _("New custom field")
 287 |         return _("Custom fields")
