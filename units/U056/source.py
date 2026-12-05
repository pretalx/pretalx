 166 | def calculate_schedule_changes(schedule) -> dict:
 167 |     result = {
 168 |         "count": 0,
 169 |         "action": "update",
 170 |         "new_talks": [],
 171 |         "canceled_talks": [],
 172 |         "moved_talks": [],
 173 |     }
 174 | 
 175 |     if not schedule.previous_schedule:
 176 |         result["action"] = "create"
 177 |         return result
 178 | 
 179 |     class Slot(NamedTuple):
 180 |         submission: object
 181 |         room: object
 182 |         local_start: object
 183 | 
 184 |     old_slots = {
 185 |         Slot(slot.submission, slot.room, slot.local_start): slot
 186 |         for slot in schedule.previous_schedule.scheduled_talks
 187 |     }
 188 |     new_slots = {
 189 |         Slot(slot.submission, slot.room, slot.local_start): slot
 190 |         for slot in schedule.scheduled_talks
 191 |     }
 192 | 
 193 |     old_slot_set = set(old_slots.keys())
 194 |     new_slot_set = set(new_slots.keys())
 195 |     old_submissions = {slot.submission for slot in old_slots}
 196 |     new_submissions = {slot.submission for slot in new_slots}
 197 |     handled_submissions = set()
 198 |     new_by_submission = defaultdict(list)
 199 |     old_by_submission = defaultdict(list)
 200 | 
 201 |     for slot in new_slot_set:
 202 |         new_by_submission[slot.submission].append(new_slots[slot])
 203 |     for slot in old_slot_set:
 204 |         old_by_submission[slot.submission].append(old_slots[slot])
 205 | 
 206 |     moved_or_missing = old_slot_set - new_slot_set - {None}
 207 |     moved_or_new = new_slot_set - old_slot_set - {None}
 208 | 
 209 |     for entry in moved_or_missing:
 210 |         if entry.submission in handled_submissions:
 211 |             continue
 212 |         if entry.submission not in new_submissions:
 213 |             result["canceled_talks"] += old_by_submission[entry.submission]
 214 |         else:
 215 |             new, canceled, moved = _handle_submission_move(
 216 |                 entry.submission, old_slots, new_slots
 217 |             )
 218 |             result["new_talks"] += new
 219 |             result["canceled_talks"] += canceled
 220 |             result["moved_talks"] += moved
 221 |         handled_submissions.add(entry.submission)
 222 | 
 223 |     for entry in moved_or_new:
 224 |         if entry.submission in handled_submissions:
 225 |             continue
 226 |         if entry.submission not in old_submissions:
 227 |             result["new_talks"] += new_by_submission[entry.submission]
 228 |         else:
 229 |             new, canceled, moved = _handle_submission_move(
 230 |                 entry.submission, old_slots, new_slots
 231 |             )
 232 |             result["new_talks"] += new
 233 |             result["canceled_talks"] += canceled
 234 |             result["moved_talks"] += moved
 235 |         handled_submissions.add(entry.submission)
 236 | 
 237 |     result["count"] = (
 238 |         len(result["new_talks"])
 239 |         + len(result["canceled_talks"])
 240 |         + len(result["moved_talks"])
 241 |     )
 242 | 
 243 |     return result
