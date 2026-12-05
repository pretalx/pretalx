  90 |     def get_generic_title(self, instance=None):
  91 |         if instance:
  92 |             return (
  93 |                 phrases.orga.team
  94 |                 + f" {phrases.base.quotation_open}{instance.name}{phrases.base.quotation_close}"
  95 |             )
  96 |         if self.action == "create":
  97 |             return _("New team")
  98 |         return _("Teams")
