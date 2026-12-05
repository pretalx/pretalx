  63 | def _deserialize_changes(serialized: dict, event) -> dict:
  64 |     submission_codes = set()
  65 |     slot_ids = set()
  66 |     room_ids = set()
  67 | 
  68 |     for item in serialized["new_talks"] + serialized["canceled_talks"]:
  69 |         if item["submission_code"]:
  70 |             submission_codes.add(item["submission_code"])
  71 |         slot_ids.add(item["id"])
  72 | 
  73 |     for item in serialized["moved_talks"]:
  74 |         if item["submission_code"]:
  75 |             submission_codes.add(item["submission_code"])
  76 |         if item["new_slot_id"]:
  77 |             slot_ids.add(item["new_slot_id"])
  78 |         if item.get("new_room"):
  79 |             room_ids.add(item["new_room"])
  80 |         if item.get("old_room"):
  81 |             room_ids.add(item["old_room"])
  82 | 
  83 |     submissions_by_code = {}
  84 |     if submission_codes:
  85 |         submissions_by_code = {
  86 |             sub.code: sub
  87 |             for sub in Submission.objects.filter(code__in=submission_codes, event=event)
  88 |             .select_related("event")
  89 |             .with_sorted_speakers()
  90 |         }
  91 | 
  92 |     slots_by_id = {}
  93 |     if slot_ids:
  94 |         slots_by_id = {
  95 |             slot.id: slot
  96 |             for slot in TalkSlot.objects.filter(id__in=slot_ids).select_related(
  97 |                 "submission", "room", "schedule"
  98 |             )
  99 |         }
 100 | 
 101 |     rooms_by_id = {}
 102 |     if room_ids:
 103 |         rooms_by_id = {
 104 |             room.id: room for room in Room.objects.filter(id__in=room_ids, event=event)
 105 |         }
 106 | 
 107 |     changes = {
 108 |         "count": serialized["count"],
 109 |         "action": serialized["action"],
 110 |         "new_talks": [],
 111 |         "canceled_talks": [],
 112 |         "moved_talks": [],
 113 |     }
 114 | 
 115 |     for item in serialized["new_talks"]:
 116 |         slot = slots_by_id.get(item["id"])
 117 |         if slot:
 118 |             submission = submissions_by_code.get(item["submission_code"])
 119 |             if submission:
 120 |                 slot.submission = submission
 121 |             changes["new_talks"].append(slot)
 122 | 
 123 |     for item in serialized["canceled_talks"]:
 124 |         slot = slots_by_id.get(item["id"])
 125 |         if slot:
 126 |             submission = submissions_by_code.get(item["submission_code"])
 127 |             if submission:
 128 |                 slot.submission = submission
 129 |             changes["canceled_talks"].append(slot)
 130 | 
 131 |     for item in serialized["moved_talks"]:
 132 |         submission = (
 133 |             submissions_by_code.get(item["submission_code"])
 134 |             if item["submission_code"]
 135 |             else None
 136 |         )
 137 |         new_slot = slots_by_id.get(item["new_slot_id"]) if item["new_slot_id"] else None
 138 | 
 139 |         if submission:
 140 |             old_room = None
 141 |             new_room = None
 142 |             if item.get("new_room"):
 143 |                 new_room = rooms_by_id.get(item["new_room"])
 144 |             if item.get("old_room"):
 145 |                 old_room = rooms_by_id.get(item["old_room"])
 146 | 
 147 |             changes["moved_talks"].append(
 148 |                 {
 149 |                     "submission": submission,
 150 |                     "old_start": (
 151 |                         parse_datetime(item["old_start"]) if item["old_start"] else None
 152 |                     ),
 153 |                     "new_start": (
 154 |                         parse_datetime(item["new_start"]) if item["new_start"] else None
 155 |                     ),
 156 |                     "old_room": old_room,
 157 |                     "new_room": new_room,
 158 |                     "new_info": item["new_info"],
 159 |                     "new_slot": new_slot,
 160 |                 }
 161 |             )
 162 | 
 163 |     return changes
