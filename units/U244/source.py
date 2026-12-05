  19 |     def __init__(self, *args, **kwargs):
  20 |         event = kwargs.pop("event", None) or getattr(self, "event", None)
  21 |         if event is None:
  22 |             raise TypeError("MailTemplateForm requires `event`")
  23 |         self.event = event
  24 |         kwargs["locales"] = event.locales
  25 |         super().__init__(*args, **kwargs)
  26 |         if not self.instance.event_id:
  27 |             self.instance.event = event
  28 |         self.fields["subject"].required = True
  29 |         self.fields["text"].required = True
