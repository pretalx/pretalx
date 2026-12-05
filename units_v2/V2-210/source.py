  26 |     def __init__(self, *args, **kwargs):
  27 |         super().__init__(*args, **kwargs)
  28 |         if self.event:
  29 |             self.fields["submission"].queryset = self.event.talks
  30 |             self.fields["speaker"].queryset = self.event.speakers
