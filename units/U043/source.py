 199 |     def _get_data(self, **kwargs):
 200 |         schedule = self.schedule
 201 |         return {
 202 |             "url": self.metadata["url"],
 203 |             "version": schedule.version,
 204 |             "base_url": self.metadata["base_url"],
 205 |             "conference": {
 206 |                 "acronym": self.event.slug,
 207 |                 "title": str(self.event.name),
 208 |                 "start": self.event.date_from.strftime("%Y-%m-%d"),
 209 |                 "end": self.event.date_to.strftime("%Y-%m-%d"),
 210 |                 "daysCount": self.event.duration,
 211 |                 "timeslot_duration": "00:05",
 212 |                 "time_zone_name": self.event.timezone,
 213 |                 "colors": {"primary": self.event.visible_primary_color},
 214 |                 "rooms": [
 215 |                     {
 216 |                         "name": str(room.name),
 217 |                         "slug": room.slug,
 218 |                         "guid": room.uuid,
 219 |                         "description": str(room.description) or None,
 220 |                         "capacity": room.capacity,
 221 |                     }
 222 |                     for room in self.export_rooms
 223 |                 ],
 224 |                 "tracks": [
 225 |                     {"name": str(track.name), "slug": track.slug, "color": track.color}
 226 |                     for track in self.event.tracks.all()
 227 |                 ],
 228 |                 "days": [
 229 |                     {
 230 |                         "index": day["index"],
 231 |                         "date": day["start"].strftime("%Y-%m-%d"),
 232 |                         "day_start": day["start"].astimezone(self.event.tz).isoformat(),
 233 |                         "day_end": day["end"].astimezone(self.event.tz).isoformat(),
 234 |                         "rooms": {
 235 |                             str(room["name"]): [
 236 |                                 {
 237 |                                     "guid": talk.uuid,
 238 |                                     "code": talk.submission.code,
 239 |                                     "id": talk.submission.id,
 240 |                                     "logo": (
 241 |                                         talk.submission.urls.image.full()
 242 |                                         if talk.submission.image
 243 |                                         else None
 244 |                                     ),
 245 |                                     "date": talk.local_start.isoformat(),
 246 |                                     "start": talk.local_start.strftime("%H:%M"),
 247 |                                     "end": talk.local_end.isoformat(),
 248 |                                     "duration": talk.export_duration,
 249 |                                     "room": str(room["name"]),
 250 |                                     "slug": talk.frab_slug,
 251 |                                     "url": talk.submission.urls.public.full(),
 252 |                                     "title": talk.submission.title,
 253 |                                     "subtitle": "",
 254 |                                     "track": (
 255 |                                         str(talk.submission.track.name)
 256 |                                         if talk.submission.track
 257 |                                         else None
 258 |                                     ),
 259 |                                     "type": str(talk.submission.submission_type.name),
 260 |                                     "language": talk.submission.content_locale,
 261 |                                     "abstract": talk.submission.abstract,
 262 |                                     "description": talk.submission.description,
 263 |                                     "recording_license": "",
 264 |                                     "do_not_record": talk.submission.do_not_record,
 265 |                                     "persons": [
 266 |                                         {
 267 |                                             "code": person.code,
 268 |                                             "name": person.get_display_name(),
 269 |                                             "avatar": (
 270 |                                                 person.profile_picture.get_avatar_url(
 271 |                                                     event=self.event
 272 |                                                 )
 273 |                                                 if person.profile_picture_id
 274 |                                                 and self.event.cfp.request_avatar
 275 |                                                 else None
 276 |                                             ),
 277 |                                             "biography": person.biography,
 278 |                                             "public_name": person.get_display_name(),  # deprecated
 279 |                                             "guid": person.guid,
 280 |                                             "url": person.urls.public.full(),
 281 |                                         }
 282 |                                         for person in talk.submission.sorted_speakers
 283 |                                     ],
 284 |                                     "links": [
 285 |                                         {
 286 |                                             "title": resource.description,
 287 |                                             "url": resource.link,
 288 |                                             "type": "related",
 289 |                                         }
 290 |                                         for resource in talk.submission.public_resources
 291 |                                         if resource.link
 292 |                                     ],
 293 |                                     "feedback_url": talk.submission.urls.feedback.full(),
 294 |                                     "origin_url": talk.submission.urls.public.full(),
 295 |                                     "attachments": [
 296 |                                         {
 297 |                                             "title": resource.description,
 298 |                                             "url": resource.resource.url,
 299 |                                             "type": "related",
 300 |                                         }
 301 |                                         for resource in talk.submission.public_resources
 302 |                                         if not resource.link
 303 |                                     ],
 304 |                                 }
 305 |                                 for talk in room["talks"]
 306 |                             ]
 307 |                             for room in day["rooms"]
 308 |                         },
 309 |                     }
 310 |                     for day in self.data
 311 |                 ],
 312 |             },
 313 |         }
