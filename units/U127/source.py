 258 |     def get_queryset(self):
 259 |         if not self.event:
 260 |             # This is just during api doc creation
 261 |             return self.queryset
 262 | 
 263 |         speakers_expanded = self.expands_path("speakers")
 264 |         prefetches = [
 265 |             sorted_speakers_prefetch(),
 266 |             Prefetch("answers", queryset=Answer.objects.select_related("question")),
 267 |             current_slots_prefetch(self.event),
 268 |             "tags",
 269 |             "resources",
 270 |         ]
 271 |         if speakers_expanded:
 272 |             prefetches.append(
 273 |                 Prefetch(
 274 |                     "speakers__answers",
 275 |                     queryset=Answer.objects.select_related("question"),
 276 |                 )
 277 |             )
 278 |             if self.can_change_submissions and self.event.cfp.request_availabilities:
 279 |                 prefetches.append("speakers__availabilities")
 280 |         if self.can_change_submissions:
 281 |             prefetches += ["reviews", "assigned_reviewers", "invitations"]
 282 |         queryset = (
 283 |             submissions_for_user(self.event, self.request.user)
 284 |             .prefetch_related(*prefetches)
 285 |             .order_by("code")
 286 |         )
 287 |         expand_prefetches = self.answer_prefetches("answers")
 288 |         expand_prefetches += self.answer_prefetches("speakers.answers")
 289 |         if expand_prefetches:
 290 |             queryset = queryset.prefetch_related(*expand_prefetches)
 291 |         if self.event.get_feature_flag("attendee_signup"):
 292 |             queryset = annotate_submission_signup_status(
 293 |                 queryset, self.event.current_schedule
 294 |             )
 295 |         return queryset
