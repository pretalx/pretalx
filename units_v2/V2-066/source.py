 334 |     def get_permissions_for_event(self, event) -> set:
 335 |         """Returns a set of all permission a user has for the given event."""
 336 |         cached = self.event_permission_cache.get(event.pk)
 337 |         if cached and "permissions" in cached:
 338 |             return cached["permissions"]
 339 |         permissions = set()
 340 |         if self.is_administrator:
 341 |             permissions = {
 342 |                 "can_create_events",
 343 |                 "can_change_teams",
 344 |                 "can_change_organiser_settings",
 345 |                 "can_change_event_settings",
 346 |                 "can_change_submissions",
 347 |                 # No reviewer permissions; even admins should not be
 348 |                 # able to review proposals without explicit perms.
 349 |             }
 350 |         teams = [
 351 |             team
 352 |             for team in self.cached_teams
 353 |             if team.organiser_id == event.organiser_id
 354 |             and (team.all_events or event.pk in team.limit_event_pks)
 355 |         ]
 356 |         reviewer_team_pks = set()
 357 |         for team in teams:
 358 |             permissions |= team.permission_set
 359 |             if not team.is_reviewer or "__all__" in reviewer_team_pks:
 360 |                 continue
 361 |             if not team.limit_track_pks:
 362 |                 # Blanket reviewer team: bypass any track restrictions.
 363 |                 # Sentinel is resolved lazily in get_reviewer_tracks.
 364 |                 reviewer_team_pks = {"__all__"}
 365 |             else:
 366 |                 reviewer_team_pks.add(team.pk)
 367 |         self.event_permission_cache[event.pk] = {
 368 |             "permissions": permissions,
 369 |             "reviewer_team_pks": reviewer_team_pks,
 370 |         }
 371 |         return permissions
