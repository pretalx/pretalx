   9 | def speaker_access_events_for_user(*, user):
  10 |     """Events on which ``user`` may see speaker information across every
  11 |     organiser they have team membership on."""
  12 |     if user.is_administrator:
  13 |         return Event.objects.all()
  14 | 
  15 |     teams = user.teams.all()
  16 |     submission_q = Q(
  17 |         organiser_id__in=teams.filter(
  18 |             can_change_submissions=True, all_events=True
  19 |         ).values_list("organiser_id", flat=True)
  20 |     ) | Q(
  21 |         pk__in=teams.filter(can_change_submissions=True, all_events=False).values_list(
  22 |             "limit_events", flat=True
  23 |         )
  24 |     )
  25 | 
  26 |     # Reviewer access: a non-track-limited reviewer team that does not force
  27 |     # hide speaker names, on an event whose active review phase allows showing
  28 |     # speaker names. Mirrors person.orga_list_speakerprofile when its reviewer
  29 |     # branch is taken.
  30 |     reviewer_teams = teams.filter(
  31 |         is_reviewer=True,
  32 |         can_change_submissions=False,
  33 |         limit_tracks__isnull=True,
  34 |         force_hide_speaker_names=False,
  35 |     )
  36 |     reviewer_event_pks = Event.objects.filter(
  37 |         Q(
  38 |             organiser_id__in=reviewer_teams.filter(all_events=True).values_list(
  39 |                 "organiser_id", flat=True
  40 |             )
  41 |         )
  42 |         | Q(
  43 |             pk__in=reviewer_teams.filter(all_events=False).values_list(
  44 |                 "limit_events", flat=True
  45 |             )
  46 |         ),
  47 |         review_phases__is_active=True,
  48 |         review_phases__can_see_speaker_names=True,
  49 |     ).values("pk")
  50 | 
  51 |     return Event.objects.filter(submission_q | Q(pk__in=reviewer_event_pks)).distinct()
