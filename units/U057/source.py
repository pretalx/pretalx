 246 | def _handle_submission_move(submission, old_slots, new_slots):
 247 |     new = []
 248 |     canceled = []
 249 |     moved = []
 250 |     all_old_slots = [
 251 |         slot for slot in old_slots.values() if slot.submission_id == submission.pk
 252 |     ]
 253 |     all_new_slots = [
 254 |         slot for slot in new_slots.values() if slot.submission_id == submission.pk
 255 |     ]
 256 |     old_sigs = {(slot.room_id, slot.start) for slot in all_old_slots}
 257 |     new_sigs = {(slot.room_id, slot.start) for slot in all_new_slots}
 258 |     old_slots_filtered = [
 259 |         slot for slot in all_old_slots if (slot.room_id, slot.start) not in new_sigs
 260 |     ]
 261 |     new_slots_filtered = [
 262 |         slot for slot in all_new_slots if (slot.room_id, slot.start) not in old_sigs
 263 |     ]
 264 |     diff = len(old_slots_filtered) - len(new_slots_filtered)
 265 | 
 266 |     if diff > 0:
 267 |         canceled = old_slots_filtered[:diff]
 268 |         old_slots_filtered = old_slots_filtered[diff:]
 269 |     elif diff < 0:
 270 |         diff = -diff
 271 |         new = new_slots_filtered[:diff]
 272 |         new_slots_filtered = new_slots_filtered[diff:]
 273 | 
 274 |     for old_slot, new_slot in zip(old_slots_filtered, new_slots_filtered, strict=True):
 275 |         moved.append(
 276 |             {
 277 |                 "submission": new_slot.submission,
 278 |                 "old_start": old_slot.local_start,
 279 |                 "new_start": new_slot.local_start,
 280 |                 "old_room": old_slot.room,
 281 |                 "new_room": new_slot.room,
 282 |                 "new_info": str(new_slot.room.speaker_info),
 283 |                 "new_slot": new_slot,
 284 |             }
 285 |         )
 286 |     return new, canceled, moved
