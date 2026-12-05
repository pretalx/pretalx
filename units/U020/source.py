 185 | def draw_grid_for_day(day, col_width=20):
 186 |     talk_list = sorted(
 187 |         (talk for room in day["rooms"] for talk in room.get("talks", [])),
 188 |         key=lambda x: x.start,
 189 |     )
 190 |     if not talk_list:
 191 |         return None
 192 | 
 193 |     global_start = day.get("first_start", min(talk.start for talk in talk_list))
 194 |     global_end = day.get("last_end", max(talk.local_end for talk in talk_list))
 195 |     talks_by_room = {
 196 |         strip_control_characters(r["name"]): r["talks"] for r in day["rooms"]
 197 |     }
 198 |     cards_by_id = {talk.pk: talk_card(talk, col_width) for talk in talk_list}
 199 |     rooms = list(talks_by_room.keys())
 200 |     lines = ["        | " + " | ".join(f"{room:<{col_width - 2}}" for room in rooms)]
 201 |     tick_times = rrule.rrule(
 202 |         rrule.HOURLY, byminute=(0, 30), dtstart=global_start, until=global_end
 203 |     )
 204 | 
 205 |     for hour in rrule.rrule(
 206 |         rrule.HOURLY, byminute=range(0, 60, 5), dtstart=global_start, until=global_end
 207 |     ):
 208 |         starting_events = {
 209 |             room: next((e for e in talks_by_room[room] if e.start == hour), None)
 210 |             for room in rooms
 211 |         }
 212 |         running_events = {
 213 |             room: next(
 214 |                 (e for e in talks_by_room[room] if e.start < hour < e.local_end), None
 215 |             )
 216 |             for room in rooms
 217 |         }
 218 |         ending_events = {
 219 |             room: next((e for e in talks_by_room[room] if e.local_end == hour), None)
 220 |             for room in rooms
 221 |         }
 222 |         lines.append(
 223 |             draw_dt_line(
 224 |                 hour,
 225 |                 hour in tick_times,
 226 |                 starting_events,
 227 |                 running_events,
 228 |                 ending_events,
 229 |                 rooms,
 230 |                 col_width,
 231 |                 cards_by_id,
 232 |             )
 233 |         )
 234 |     return "\n".join(lines)
