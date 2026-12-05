  39 |     def get_queryset(self):
  40 |         event = self.request.event
  41 |         qs = (
  42 |             speakers_for_event(event)
  43 |             .order_by(Lower("effective_name"))
  44 |             .prefetch_related(
  45 |                 Prefetch(
  46 |                     "submissions",
  47 |                     queryset=talks_for_event(event),
  48 |                     to_attr="visible_talks",
  49 |                 )
  50 |             )
  51 |         )
  52 |         if query := self.request.GET.get("q"):
  53 |             qs = qs.filter(effective_name__icontains=query)
  54 |         return qs
