 110 |     def get_context_data(self, **kwargs):
 111 |         ctx = super().get_context_data(**kwargs)
 112 |         ctx["speakers"] = self.submission.sorted_speakers
 113 |         schedule = (
 114 |             self.request.event.current_schedule or self.request.event.wip_schedule
 115 |         )
 116 |         if not self.request.user.has_perm("schedule.view_schedule", schedule):
 117 |             return ctx
 118 |         ctx["talk_slots"] = talk_slots = (
 119 |             schedule.talks.filter(submission=self.submission, room__isnull=False)
 120 |             .select_related("room", "schedule", "submission", "submission__event")
 121 |             .order_by("start")
 122 |         )
 123 |         if self.scheduling_information_visible:
 124 |             ctx.update(self.get_slot_context(list(talk_slots)))
 125 |         return ctx
