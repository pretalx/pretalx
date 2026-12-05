   9 | def build_widget_data(
  10 |     schedule,
  11 |     all_talks=False,
  12 |     filter_updated=None,
  13 |     all_rooms=False,
  14 |     include_blockers=False,
  15 | ):
  16 |     talks = (
  17 |         schedule.talks.all() if all_talks else schedule.talks.filter(is_visible=True)
  18 |     )
  19 |     if not include_blockers:
  20 |         talks = talks.exclude(slot_type=SlotType.BLOCKER)
  21 |     if filter_updated:
  22 |         talks = talks.filter(updated__gte=filter_updated)
  23 |     talks = (
  24 |         talks.select_related(
  25 |             "submission",
  26 |             "room",
  27 |             "submission__track",
  28 |             "submission__event",
  29 |             "submission__submission_type",
  30 |         )
  31 |         .prefetch_related("submission__tags")
  32 |         .with_sorted_speakers()
  33 |     )
  34 |     show_signup = schedule.event.get_feature_flag("attendee_signup")
  35 |     if show_signup:
  36 |         talks = annotate_slot_signup_status(talks)
  37 |     talks = talks.order_by("start")
  38 |     all_event_rooms = list(rooms_for_schedule(schedule))
  39 |     rooms = set(all_event_rooms) if all_rooms else set()
  40 |     tracks = set()
  41 |     tags = set()
  42 |     speakers = set()
  43 |     result = {
  44 |         "talks": [],
  45 |         "version": schedule.version,
  46 |         "schedule_id": schedule.pk,
  47 |         "timezone": schedule.event.timezone,
  48 |         "event_start": schedule.event.date_from.isoformat(),
  49 |         "event_end": schedule.event.date_to.isoformat(),
  50 |     }
  51 |     show_do_not_record = schedule.event.cfp.request_do_not_record
  52 |     for talk in talks:
  53 |         if talk.room:
  54 |             rooms.add(talk.room)
  55 |         if talk.submission:
  56 |             if not talk.submission.get_duration() and not (talk.start and talk.end):
  57 |                 continue
  58 |             tracks.add(talk.submission.track)
  59 |             speakers |= set(talk.submission.sorted_speakers)
  60 |             public_tags = talk.submission.public_tags
  61 |             tags.update(public_tags)
  62 |             talk_data = {
  63 |                 "code": talk.submission.code,
  64 |                 "id": talk.id,
  65 |                 "title": talk.submission.title,
  66 |                 "abstract": talk.submission.abstract,
  67 |                 "speakers": [
  68 |                     speaker.code for speaker in talk.submission.sorted_speakers
  69 |                 ],
  70 |                 "track": talk.submission.track_id,
  71 |                 "start": talk.local_start,
  72 |                 "end": talk.local_end,
  73 |                 "room": talk.room_id,
  74 |                 "duration": talk.submission.get_duration(),
  75 |                 "updated": talk.updated.isoformat(),
  76 |                 "content_locale": talk.submission.content_locale,
  77 |                 "content_lang": talk.submission.content_language_tag,
  78 |                 "tags": [tag.pk for tag in public_tags],
  79 |             }
  80 |             if all_talks:
  81 |                 talk_data["state"] = talk.submission.state
  82 |             if show_do_not_record:
  83 |                 talk_data["do_not_record"] = talk.submission.do_not_record
  84 |             if show_signup:
  85 |                 talk_data["signup_status"] = talk.signup_status
  86 |             result["talks"].append(talk_data)
  87 |         else:
  88 |             result["talks"].append(
  89 |                 {
  90 |                     "id": talk.id,
  91 |                     "title": talk.description,
  92 |                     "start": talk.start,
  93 |                     "end": talk.local_end,
  94 |                     "room": talk.room_id,
  95 |                     "slot_type": talk.slot_type,
  96 |                 }
  97 |             )
  98 |     tracks.discard(None)
  99 |     tracks = sorted(tracks, key=lambda track: track.position or 0)
 100 |     result["tracks"] = [
 101 |         {
 102 |             "id": track.id,
 103 |             "name": track.name,
 104 |             "description": track.description,
 105 |             "color": track.color,
 106 |         }
 107 |         for track in tracks
 108 |     ]
 109 |     result["tags"] = [
 110 |         {"id": tag.pk, "name": tag.tag, "color": tag.color}
 111 |         for tag in sorted(tags, key=lambda tag: tag.tag.lower())
 112 |     ]
 113 |     result["rooms"] = [
 114 |         {"id": room.id, "name": room.name, "description": room.description}
 115 |         for room in all_event_rooms
 116 |         if room in rooms
 117 |     ]
 118 |     include_avatar = schedule.event.cfp.request_avatar
 119 |     result["speakers"] = [
 120 |         {
 121 |             "code": speaker.code,
 122 |             "name": speaker.get_display_name(),
 123 |             "avatar": (
 124 |                 speaker.get_avatar_url(event=schedule.event) or None
 125 |                 if include_avatar
 126 |                 else None
 127 |             ),
 128 |             "avatar_thumbnail_default": (
 129 |                 speaker.profile_picture.get_avatar_url(
 130 |                     event=schedule.event, thumbnail="default"
 131 |                 )
 132 |                 if include_avatar and speaker.profile_picture_id
 133 |                 else None
 134 |             ),
 135 |             "avatar_thumbnail_tiny": (
 136 |                 speaker.profile_picture.get_avatar_url(
 137 |                     event=schedule.event, thumbnail="tiny"
 138 |                 )
 139 |                 if include_avatar and speaker.profile_picture_id
 140 |                 else None
 141 |             ),
 142 |         }
 143 |         for speaker in speakers
 144 |     ]
 145 |     return result
