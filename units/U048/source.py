  11 | def build_changelog(event, limit=None):
  12 |     """Return released schedules of ``event`` hydrated for changelog-style
  13 |     presentation (used by the Atom feed).
  14 |     """
  15 |     schedules = list(published_schedules(event))
  16 |     if not schedules:
  17 |         return schedules
  18 |     if limit:
  19 |         schedules = schedules[: limit + 1]
  20 | 
  21 |     for i, schedule in enumerate(schedules):
  22 |         schedule.__dict__["previous_schedule"] = (
  23 |             schedules[i + 1] if i + 1 < len(schedules) else None
  24 |         )
  25 | 
  26 |     slots = list(
  27 |         TalkSlot.objects.filter(
  28 |             schedule_id__in=[s.pk for s in schedules],
  29 |             room__isnull=False,
  30 |             start__isnull=False,
  31 |             is_visible=True,
  32 |             submission__isnull=False,
  33 |         )
  34 |     )
  35 | 
  36 |     # We populate rooms and submissions manually, as otherwise the query will
  37 |     # return each room and each submission roughly once per version, resulting
  38 |     # in tens of thousands of wide rows for events with many releases.
  39 |     rooms = {
  40 |         room.pk: room
  41 |         for room in Room.objects.filter(pk__in={slot.room_id for slot in slots})
  42 |     }
  43 |     submissions = {
  44 |         submission.pk: submission
  45 |         for submission in Submission.all_objects.filter(
  46 |             pk__in={slot.submission_id for slot in slots}
  47 |         ).with_sorted_speakers()
  48 |     }
  49 |     for submission in submissions.values():
  50 |         submission.event = event
  51 |     schedules_by_id = {schedule.pk: schedule for schedule in schedules}
  52 | 
  53 |     slots_by_schedule = defaultdict(list)
  54 |     for slot in slots:
  55 |         slot.room = rooms[slot.room_id]
  56 |         slot.submission = submissions[slot.submission_id]
  57 |         slot.schedule = schedules_by_id[slot.schedule_id]
  58 |         slots_by_schedule[slot.schedule_id].append(slot)
  59 |     for schedule in schedules:
  60 |         schedule.__dict__["scheduled_talks"] = slots_by_schedule.get(schedule.pk, [])
  61 | 
  62 |     return schedules[:limit] if limit else schedules
