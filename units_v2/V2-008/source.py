  64 |     @cached_property
  65 |     def data(self):
  66 |         event = self.event
  67 |         schedule = self.schedule
  68 | 
  69 |         base_qs = (
  70 |             schedule.talks.all()
  71 |             if self.with_accepted
  72 |             else schedule.talks.filter(is_visible=True)
  73 |         ).filter(self.talks_filter or Q())
  74 |         talks = (
  75 |             base_qs.select_related(
  76 |                 "submission",
  77 |                 "submission__event",
  78 |                 "submission__submission_type",
  79 |                 "submission__track",
  80 |                 "room",
  81 |             )
  82 |             .with_sorted_speakers()
  83 |             .order_by("start")
  84 |         )
  85 |         if self.with_resources:
  86 |             talks = talks.prefetch_related("submission__resources")
  87 |         if self.with_tags:
  88 |             talks = talks.prefetch_related("submission__tags")
  89 |         if event.get_feature_flag("attendee_signup"):
  90 |             talks = annotate_slot_signup_status(talks)
  91 |         data = {
  92 |             current_date.date(): {
  93 |                 "index": index + 1,
  94 |                 "start": current_date.replace(hour=DAY_START_HOUR, minute=0).astimezone(
  95 |                     event.tz
  96 |                 ),
  97 |                 "end": current_date.replace(
  98 |                     hour=DAY_START_HOUR - 1, minute=59
  99 |                 ).astimezone(event.tz)
 100 |                 + dt.timedelta(days=1),
 101 |                 "first_start": None,
 102 |                 "last_end": None,
 103 |                 "rooms": {},
 104 |             }
 105 |             for index, current_date in enumerate(
 106 |                 event.datetime_from + dt.timedelta(days=days)
 107 |                 for days in range((event.date_to - event.date_from).days + 1)
 108 |             )
 109 |         }
 110 | 
 111 |         for talk in talks:
 112 |             if (
 113 |                 not talk.start
 114 |                 or not talk.room
 115 |                 or (not talk.submission and not self.with_breaks)
 116 |             ):
 117 |                 continue
 118 |             talk_date = talk.local_start.date()
 119 |             if talk.local_start.hour < 3 and talk_date != event.date_from:
 120 |                 talk_date -= dt.timedelta(days=1)
 121 |             day_data = data.get(talk_date)
 122 |             if not day_data:
 123 |                 continue
 124 |             if str(talk.room.name) not in day_data["rooms"]:
 125 |                 day_data["rooms"][str(talk.room.name)] = {
 126 |                     "id": talk.room.id,
 127 |                     "guid": talk.room.uuid,
 128 |                     "name": talk.room.name,
 129 |                     "description": talk.room.description,
 130 |                     "position": talk.room.position,
 131 |                     "talks": [talk],
 132 |                 }
 133 |             else:
 134 |                 day_data["rooms"][str(talk.room.name)]["talks"].append(talk)
 135 |             if not day_data["first_start"] or talk.start < day_data["first_start"]:
 136 |                 day_data["first_start"] = talk.start
 137 |             if not day_data["last_end"] or talk.local_end > day_data["last_end"]:
 138 |                 day_data["last_end"] = talk.local_end
 139 | 
 140 |         for day in data.values():
 141 |             day["rooms"] = sorted(
 142 |                 day["rooms"].values(),
 143 |                 key=lambda room: (
 144 |                     room["position"] if room["position"] is not None else room["id"]
 145 |                 ),
 146 |             )
 147 |         return data.values()
