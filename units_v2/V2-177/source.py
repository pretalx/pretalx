  78 |     def get_context_data(self, **kwargs):
  79 |         context = super().get_context_data(**kwargs)
  80 |         context["current_orga_events"] = []
  81 |         context["past_orga_events"] = []
  82 |         for event in self.queryset:
  83 |             if event.date_to >= now().date():
  84 |                 context["current_orga_events"].insert(0, event)
  85 |             else:
  86 |                 context["past_orga_events"].append(event)
  87 |         context["speaker_events"] = speaker_events_for_user(self.request.user)
  88 |         return context
