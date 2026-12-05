  25 | def build_slot_vevent(slot, calendar, *, creation_time=None, netloc=None):
  26 |     """Append a VEVENT for *slot* to *calendar*. No-op if the slot is incomplete."""
  27 |     if not slot.start or not slot.local_end or not slot.room or not slot.submission:
  28 |         return
  29 |     import icalendar  # noqa: PLC0415 -- slow import
  30 | 
  31 |     creation_time = creation_time or dt.datetime.now(ZoneInfo("UTC"))
  32 |     netloc = netloc or get_netloc(slot.event)
  33 | 
  34 |     vevent = icalendar.Event()
  35 |     vevent.add(
  36 |         "summary",
  37 |         strip_control_characters(
  38 |             f"{slot.submission.title} - {slot.submission.display_speaker_names}"
  39 |         ),
  40 |     )
  41 |     vevent.add("dtstamp", creation_time)
  42 |     vevent.add("location", strip_control_characters(slot.room.name))
  43 |     vevent.add(
  44 |         "uid",
  45 |         f"pretalx-{slot.submission.event.slug}-{slot.submission.code}{slot.id_suffix}@{netloc}",
  46 |     )
  47 |     vevent.add("dtstart", slot.local_start)
  48 |     vevent.add("dtend", slot.local_end)
  49 |     vevent.add("description", strip_control_characters(slot.submission.abstract))
  50 |     vevent.add("url", slot.submission.urls.public.full())
  51 |     calendar.add_component(vevent)
