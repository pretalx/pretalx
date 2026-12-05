   9 | def check_access_permissions(organiser, exclude_team=None):
  10 |     """Validate that an organiser still has the required team coverage.
  11 | 
  12 |     Run inside a transaction after any team or permission change. Raises if
  13 |     coverage is broken, returns a list of ``(code, message)`` warnings for
  14 |     softer issues that should be surfaced but not block the change.
  15 | 
  16 |     Pass ``exclude_team`` to dry-run the deletion of that team.
  17 |     """
  18 |     warnings = []
  19 |     qs = (
  20 |         organiser.teams.all()
  21 |         .annotate(member_count=Count("members"))
  22 |         .filter(member_count__gt=0)
  23 |         .prefetch_related("limit_events")
  24 |     )
  25 |     if exclude_team is not None:
  26 |         qs = qs.exclude(pk=exclude_team.pk)
  27 |     teams = list(qs)  # Prevent knock-on queries
  28 |     if not [t for t in teams if t.can_change_teams]:
  29 |         raise ValidationError(
  30 |             _(
  31 |                 "There must be at least one team with the permission to change teams, as otherwise nobody can create new teams or grant permissions to existing teams."
  32 |             )
  33 |         )
  34 |     if not [t for t in teams if t.can_create_events]:
  35 |         warnings.append(
  36 |             (
  37 |                 "no_can_create_events",
  38 |                 _("Nobody on your teams has the permission to create new events."),
  39 |             )
  40 |         )
  41 |     if not [t for t in teams if t.can_change_organiser_settings]:
  42 |         warnings.append(
  43 |             (
  44 |                 "no_can_change_organiser_settings",
  45 |                 _(
  46 |                     "Nobody on your teams has the permission to change organiser-level settings."
  47 |                 ),
  48 |             )
  49 |         )
  50 | 
  51 |     for event in organiser.events.all():
  52 |         event_teams = [
  53 |             t for t in teams if t.all_events or event in t.limit_events.all()
  54 |         ]
  55 |         if not event_teams:
  56 |             raise ValidationError(
  57 |                 str(
  58 |                     _(
  59 |                         "There must be at least one team with access to every event. Currently, nobody has access to {event_name}."
  60 |                     )
  61 |                 ).format(event_name=event.name)
  62 |             )
  63 |         if not [t for t in event_teams if t.can_change_event_settings]:
  64 |             warnings.append(
  65 |                 (
  66 |                     "no_can_change_event_settings",
  67 |                     str(
  68 |                         _(
  69 |                             "Nobody on your teams has the permissions to change settings for the event {event_name}"
  70 |                         )
  71 |                     ).format(event_name=event.name),
  72 |                 )
  73 |             )
  74 |     return warnings
