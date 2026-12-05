 243 | def serialize_slot(slot, warnings=None):
 244 |     base_data = serialize_break(slot)
 245 |     if slot.submission:
 246 |         submission_data = {
 247 |             "id": slot.pk,
 248 |             "title": str(slot.submission.title),
 249 |             "speakers": [
 250 |                 {"name": speaker.get_display_name()}
 251 |                 for speaker in slot.submission.sorted_speakers
 252 |             ],
 253 |             "submission_type": str(slot.submission.submission_type.name),
 254 |             "track": (
 255 |                 {
 256 |                     "name": str(slot.submission.track.name),
 257 |                     "color": slot.submission.track.color,
 258 |                 }
 259 |                 if slot.submission.track
 260 |                 else None
 261 |             ),
 262 |             "state": slot.submission.state,
 263 |             "description": str(slot.submission.description),
 264 |             "abstract": str(slot.submission.abstract),
 265 |             "notes": slot.submission.notes,
 266 |             "duration": slot.submission.duration
 267 |             or slot.submission.submission_type.default_duration,
 268 |             "content_locale": slot.submission.content_locale,
 269 |             "do_not_record": slot.submission.do_not_record,
 270 |             "room": slot.room.pk if slot.room else None,
 271 |             "start": slot.local_start.isoformat() if slot.start else None,
 272 |             "end": slot.local_end.isoformat() if slot.end else None,
 273 |             "url": slot.submission.orga_urls.base,
 274 |             "warnings": warnings or [],
 275 |         }
 276 |         return {**base_data, **submission_data}
 277 |     return base_data
