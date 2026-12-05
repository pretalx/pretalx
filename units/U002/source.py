 153 | @scopes_disabled()
 154 | def copy_event_data(event, source, skip_attributes=None, teams=()):
 155 |     """Copy configuration from ``source`` onto ``event`` in place.
 156 | 
 157 |     Dates are shifted based on the ``date_from`` delta. Triggers
 158 |     ``initialise_event`` to make sure the resulting event is complete.
 159 |     """
 160 |     delta = event.date_from - source.date_from
 161 | 
 162 |     clonable_attributes = [
 163 |         "locale",
 164 |         "locales",
 165 |         "primary_color",
 166 |         "timezone",
 167 |         "email",
 168 |         "plugins",
 169 |         "feature_flags",
 170 |         "display_settings",
 171 |         "review_settings",
 172 |         "mail_settings",
 173 |         "attendee_signup_settings",
 174 |         "content_locales",
 175 |         "landing_page_text",
 176 |         "featured_sessions_text",
 177 |     ]
 178 |     if skip_attributes:
 179 |         clonable_attributes = [
 180 |             attr for attr in clonable_attributes if attr not in skip_attributes
 181 |         ]
 182 |     for attribute in clonable_attributes:
 183 |         setattr(event, attribute, getattr(source, attribute))
 184 |     event.save()
 185 | 
 186 |     for extra_link in source.extra_links.all():
 187 |         extra_link.pk = None
 188 |         extra_link.event = event
 189 |         extra_link.save()
 190 | 
 191 |     event.mail_templates.all().delete()
 192 |     for mail_template in source.mail_templates.filter(is_auto_created=False):
 193 |         mail_template.pk = None
 194 |         mail_template.event = event
 195 |         mail_template.save()
 196 | 
 197 |     # Submission types need a bespoke loop: the target's CfP already
 198 |     # points at a freshly-created default type, which we have to swap
 199 |     # for the source's default before deleting the placeholder.
 200 |     event.submission_types.exclude(pk=event.cfp.default_type_id).delete()
 201 |     submission_type_map = {}
 202 |     for submission_type in source.submission_types.all():
 203 |         old_pk = submission_type.pk
 204 |         is_default = submission_type == source.cfp.default_type
 205 |         submission_type.pk = None
 206 |         submission_type.event = event
 207 |         submission_type.save()
 208 |         submission_type_map[old_pk] = submission_type
 209 |         if is_default:
 210 |             old_default = event.cfp.default_type
 211 |             event.cfp.default_type = submission_type
 212 |             event.cfp.save()
 213 |             old_default.delete(skip_log=True)
 214 | 
 215 |     track_map = {}
 216 |     for track in source.tracks.all():
 217 |         old_pk = track.pk
 218 |         track.pk = None
 219 |         track.event = event
 220 |         track.save()
 221 |         track_map[old_pk] = track
 222 | 
 223 |     for team in teams:
 224 |         team.limit_events.add(event)
 225 |         track_pks = team.limit_tracks.values_list("pk", flat=True)
 226 |         team.limit_tracks.add(*(track_map[pk] for pk in track_pks if pk in track_map))
 227 | 
 228 |     tag_map = {}
 229 |     for tag in source.tags.all():
 230 |         old_pk = tag.pk
 231 |         tag.pk = None
 232 |         tag.event = event
 233 |         tag.save()
 234 |         tag_map[old_pk] = tag
 235 | 
 236 |     if not event.rooms.exists():
 237 |         # Rooms own availabilities (FK), and we shift each availability
 238 |         # by the date delta — bespoke loop.
 239 |         for room in source.rooms.visible():
 240 |             availabilities = list(room.availabilities.all())
 241 |             room.pk = None
 242 |             room.event = event
 243 |             room.save()
 244 |             for availability in availabilities:
 245 |                 availability.pk = None
 246 |                 availability.room = room
 247 |                 availability.event = event
 248 |                 availability.start += delta
 249 |                 availability.end += delta
 250 |                 availability.save()
 251 | 
 252 |     # Questions own options (FK) and have two m2m to remapped collections.
 253 |     question_map = {}
 254 |     for question in source.questions.all():
 255 |         old_pk = question.pk
 256 |         options = list(question.options.all())
 257 |         track_pks = list(question.tracks.values_list("pk", flat=True))
 258 |         type_pks = list(question.submission_types.values_list("pk", flat=True))
 259 |         question.pk = None
 260 |         question.event = event
 261 |         question.save()
 262 |         question.tracks.set([track_map[pk] for pk in track_pks])
 263 |         question.submission_types.set([submission_type_map[pk] for pk in type_pks])
 264 |         for option in options:
 265 |             option.pk = None
 266 |             option.question = question
 267 |             option.save()
 268 |         question_map[old_pk] = question
 269 | 
 270 |     information_map = {}
 271 |     for information in source.information.all():
 272 |         old_pk = information.pk
 273 |         track_pks = list(information.limit_tracks.values_list("pk", flat=True))
 274 |         type_pks = list(information.limit_types.values_list("pk", flat=True))
 275 |         information.pk = None
 276 |         information.event = event
 277 |         information.save()
 278 |         information.limit_tracks.set([track_map[pk] for pk in track_pks])
 279 |         information.limit_types.set([submission_type_map[pk] for pk in type_pks])
 280 |         information_map[old_pk] = information
 281 | 
 282 |     event.review_phases.all().delete()
 283 | 
 284 |     # Review phases are date-shifted and force-deactivated.
 285 |     for review_phase in source.review_phases.all():
 286 |         review_phase.pk = None
 287 |         review_phase.event = event
 288 |         review_phase.is_active = False
 289 |         if review_phase.start:
 290 |             review_phase.start += delta
 291 |         if review_phase.end:
 292 |             review_phase.end += delta
 293 |         review_phase.save()
 294 | 
 295 |     event.score_categories.all().delete()
 296 |     # Score categories own scores (FK) and have a tracks m2m.
 297 |     score_category_map = {}
 298 |     for score_category in source.score_categories.all():
 299 |         old_pk = score_category.pk
 300 |         scores = list(score_category.scores.all())
 301 |         track_pks = list(score_category.limit_tracks.values_list("pk", flat=True))
 302 |         score_category.pk = None
 303 |         score_category.event = event
 304 |         score_category.save()
 305 |         score_category.limit_tracks.set([track_map[pk] for pk in track_pks])
 306 |         for score in scores:
 307 |             score.pk = None
 308 |             score.category = score_category
 309 |             score.save()
 310 |         score_category_map[old_pk] = score_category
 311 | 
 312 |     for sett in source.settings._objects.all():  # noqa: SLF001 -- hierarkey internal
 313 |         if sett.value.startswith("file://"):
 314 |             continue
 315 |         sett.object = event
 316 |         sett.pk = None
 317 |         sett.save()
 318 |     event.settings.flush()
 319 | 
 320 |     for user_prefs in source.user_preferences.all():
 321 |         user_prefs.pk = None
 322 |         user_prefs.event = event
 323 |         user_prefs.save()
 324 | 
 325 |     event.cfp.copy_data_from(source.cfp, skip_attributes=skip_attributes)
 326 |     event_copy_data.send(
 327 |         sender=event,
 328 |         other=source.slug,
 329 |         question_map=question_map,
 330 |         track_map=track_map,
 331 |         submission_type_map=submission_type_map,
 332 |         tag_map=tag_map,
 333 |         score_category_map=score_category_map,
 334 |         speaker_information_map=information_map,
 335 |     )
 336 |     initialise_event(event)
