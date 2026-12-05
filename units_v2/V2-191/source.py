 219 |     @cached_property
 220 |     def id_suffix(self):
 221 |         if not self.event.get_feature_flag("present_multiple_times"):
 222 |             return ""
 223 |         all_slots = list(
 224 |             TalkSlot.objects.filter(
 225 |                 submission_id=self.submission_id, schedule_id=self.schedule_id
 226 |             ).order_by("start")
 227 |         )
 228 |         if len(all_slots) == 1:
 229 |             return ""
 230 |         return "-" + str(all_slots.index(self))
