 171 | def get_all_talk_warnings(schedule, ids=None, filter_updated=None):
 172 |     show_signup_warnings = schedule.event.get_feature_flag("attendee_signup")
 173 |     talks = (
 174 |         schedule.talks.filter(
 175 |             submission__isnull=False, start__isnull=False, room__isnull=False
 176 |         )
 177 |         .select_related(
 178 |             "submission",
 179 |             "submission__submission_type",
 180 |             "submission__track",
 181 |             "room",
 182 |             "submission__event",
 183 |             "schedule__event",
 184 |         )
 185 |         .with_sorted_speakers()
 186 |         .prefetch_related("submission__speakers__availabilities")
 187 |     )
 188 |     if show_signup_warnings:
 189 |         talks = annotate_slot_requires_signup(talks)
 190 |     if filter_updated:
 191 |         talks = talks.filter(updated__gte=filter_updated)
 192 |     with_speakers = schedule.event.cfp.request_availabilities
 193 |     room_avails = defaultdict(
 194 |         list,
 195 |         {
 196 |             room.pk: room.full_availability
 197 |             for room in schedule.event.rooms.visible().prefetch_related(
 198 |                 "availabilities"
 199 |             )
 200 |         },
 201 |     )
 202 |     talk_list = list(talks)
 203 |     if talk_list:
 204 |         is_full_scan = not filter_updated
 205 |         subset_pks = None if is_full_scan else {t.pk for t in talk_list}
 206 |         # Pull extra slots so overlaps against them are detected: breaks
 207 |         # (no submission, excluded from ``talks``) for the full scan, every
 208 |         # other scheduled slot for subset mode.
 209 |         extra_slots_qs = (
 210 |             schedule.talks.filter(start__isnull=False, room__isnull=False)
 211 |             .select_related("submission", "submission__submission_type")
 212 |             .with_sorted_speakers()
 213 |         )
 214 |         if is_full_scan:
 215 |             extra_slots_qs = extra_slots_qs.filter(submission__isnull=True)
 216 |         else:
 217 |             extra_slots_qs = extra_slots_qs.exclude(pk__in=subset_pks)
 218 |         scan_set = talk_list + list(extra_slots_qs)
 219 |         room_overlap_ids, speaker_overlaps_by_talk = _compute_overlap_maps(
 220 |             scan_set, subset_pks=subset_pks
 221 |         )
 222 |     else:
 223 |         room_overlap_ids, speaker_overlaps_by_talk = set(), {}
 224 |     result = {}
 225 |     for talk in talk_list:
 226 |         talk_warnings = get_talk_warnings(
 227 |             schedule,
 228 |             talk=talk,
 229 |             with_speakers=with_speakers,
 230 |             room_avails=room_avails.get(talk.room_id) if talk.room_id else None,
 231 |             room_overlap_ids=room_overlap_ids,
 232 |             speaker_overlaps_by_talk=speaker_overlaps_by_talk,
 233 |         )
 234 |         if talk_warnings:
 235 |             result[talk] = talk_warnings
 236 |     return result
