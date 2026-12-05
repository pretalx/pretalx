 113 |     def get_context_data(self, **kwargs):
 114 |         kwargs.setdefault("step", self)
 115 |         kwargs.setdefault("event", self.event)
 116 |         kwargs.setdefault("prev_url", self.get_prev_url(self.request))
 117 |         kwargs.setdefault("next_url", self.get_next_url(self.request))
 118 |         kwargs.setdefault(
 119 |             "cfp_flow",
 120 |             [
 121 |                 step
 122 |                 for step in self.event.cfp_flow.steps
 123 |                 if step.is_applicable(self.request)
 124 |             ],
 125 |         )
 126 |         return kwargs
