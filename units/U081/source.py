  16 | def _serialize_changes(changes: dict) -> dict:
  17 |     serialized = {
  18 |         "count": changes["count"],
  19 |         "action": changes["action"],
  20 |         "new_talks": [],
  21 |         "canceled_talks": [],
  22 |         "moved_talks": [],
  23 |     }
  24 | 
  25 |     for talk in changes["new_talks"]:
  26 |         serialized["new_talks"].append(
  27 |             {
  28 |                 "id": talk.id,
  29 |                 "submission_code": (talk.submission.code if talk.submission else None),
  30 |             }
  31 |         )
  32 | 
  33 |     for talk in changes["canceled_talks"]:
  34 |         serialized["canceled_talks"].append(
  35 |             {
  36 |                 "id": talk.id,
  37 |                 "submission_code": (talk.submission.code if talk.submission else None),
  38 |             }
  39 |         )
  40 | 
  41 |     for moved in changes["moved_talks"]:
  42 |         serialized["moved_talks"].append(
  43 |             {
  44 |                 "submission_code": (
  45 |                     moved["submission"].code if moved["submission"] else None
  46 |                 ),
  47 |                 "old_start": (
  48 |                     moved["old_start"].isoformat() if moved["old_start"] else None
  49 |                 ),
  50 |                 "new_start": (
  51 |                     moved["new_start"].isoformat() if moved["new_start"] else None
  52 |                 ),
  53 |                 "old_room": moved["old_room"].pk if moved["old_room"] else None,
  54 |                 "new_room": moved["new_room"].pk if moved["new_room"] else None,
  55 |                 "new_info": moved["new_info"],
  56 |                 "new_slot_id": moved["new_slot"].id if moved["new_slot"] else None,
  57 |             }
  58 |         )
  59 | 
  60 |     return serialized
