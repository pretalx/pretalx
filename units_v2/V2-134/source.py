  78 |     def __init__(self, *args, **kwargs):
  79 |         super().__init__(*args, **kwargs)
  80 |         request = kwargs.get("context", {}).get("request")
  81 |         if request and hasattr(request, "organiser"):
  82 |             self.fields[
  83 |                 "limit_events"
  84 |             ].child_relation.queryset = request.organiser.events.all()
  85 |             self.fields["limit_tracks"].child_relation.queryset = Track.objects.filter(
  86 |                 event__organiser=request.organiser
  87 |             )
  88 |             self.fields["invites"].child_relation.queryset = TeamInvite.objects.filter(
  89 |                 team__organiser=request.organiser
  90 |             )
  91 |         if (
  92 |             self.instance
  93 |             and not isinstance(self.instance, list)
  94 |             and not self.instance._state.adding
  95 |         ):
  96 |             self.fields[
  97 |                 "limit_events"
  98 |             ].child_relation.queryset = self.instance.events.all()
  99 |             self.fields["members"].child_relation.queryset = self.instance.members.all()
