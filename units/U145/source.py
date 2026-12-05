 138 | def _signup_capacity_warnings(talk):
 139 |     if (
 140 |         not talk.schedule.event.get_feature_flag("attendee_signup")
 141 |         or not talk.room
 142 |         or not talk.room.capacity
 143 |     ):
 144 |         return []
 145 |     annotated = getattr(talk, "_annotated_requires_signup", None)
 146 |     if annotated is None:
 147 |         annotated = talk.submission.requires_signup
 148 |     if not annotated:
 149 |         return []
 150 |     capacity = talk.submission.attendee_signup_capacity
 151 |     if capacity is None or talk.room.capacity >= capacity:
 152 |         return []
 153 |     return [
 154 |         {
 155 |             "type": "signup_room_too_small",
 156 |             "message": str(
 157 |                 _(
 158 |                     "Room {room_name} has less space ({room_cap}) "
 159 |                     "than the session’s signup capacity ({session_cap})."
 160 |                 )
 161 |             ).format(
 162 |                 room_name=f"{phrases.base.quotation_open}{talk.room.name}{phrases.base.quotation_close}",
 163 |                 room_cap=talk.room.capacity,
 164 |                 session_cap=capacity,
 165 |             ),
 166 |             "url": talk.submission.orga_urls.base,
 167 |         }
 168 |     ]
