  17 |     def __init__(self, *args, event, **kwargs):
  18 |         self.event = event
  19 |         initial = kwargs.get("initial", {})
  20 |         if not kwargs.get("instance"):
  21 |             initial["code"] = SubmitterAccessCode.generate_code()
  22 |         kwargs["initial"] = initial
  23 |         super().__init__(*args, **kwargs)
  24 |         self.fields["submission_types"].queryset = SubmissionType.objects.filter(
  25 |             event=self.event
  26 |         )
  27 |         if event.has_active_tracks:
  28 |             self.fields["tracks"].queryset = Track.objects.filter(event=self.event)
  29 |         else:
  30 |             self.fields.pop("tracks")
