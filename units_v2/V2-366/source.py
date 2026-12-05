  13 |     def __init__(self, *args, event, **kwargs):
  14 |         super().__init__(*args, event=event, **kwargs)
  15 |         self.instance.event = event
  16 |         self.fields["limit_types"].queryset = event.submission_types.all()
  17 |         if event.has_active_tracks:
  18 |             self.fields["limit_tracks"].queryset = event.tracks.all()
  19 |         else:
  20 |             self.fields.pop("limit_tracks")
