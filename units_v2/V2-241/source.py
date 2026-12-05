 505 |     def __init__(self, *args, event=None, instance=None, resolution=None, **kwargs):
 506 |         self.event = event
 507 |         self.instance = instance
 508 |         self.resolution = resolution
 509 |         kwargs.setdefault("help_text", self.default_help_text)
 510 |         self.added_help_text = self.default_help_text
 511 | 
 512 |         if "initial" not in kwargs and self.instance and self.event:
 513 |             kwargs["initial"] = self._serialize(self.event, self.instance)
 514 | 
 515 |         super().__init__(*args, **kwargs)
