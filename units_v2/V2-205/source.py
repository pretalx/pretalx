 279 |     def get_schedule_data(self):
 280 |         schedule = self.get_object()
 281 |         data = ScheduleData(
 282 |             schedule,
 283 |             with_accepted=not schedule.version,
 284 |             with_breaks=True,
 285 |             with_tags=True,
 286 |         ).data
 287 |         for date in data:
 288 |             rooms = date.pop("rooms")
 289 |             talks = [talk for room in rooms for talk in room.get("talks", [])]
 290 |             talks.sort(key=talk_sort_key)
 291 |             date["talks"] = talks
 292 |         return {"data": list(data)}
