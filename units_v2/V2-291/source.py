 414 |     def __init__(self, *args, **kwargs):
 415 |         self.event = kwargs.pop("event", None)
 416 |         if self.event:
 417 |             kwargs["locales"] = self.event.locales
 418 |         super().__init__(*args, **kwargs)
