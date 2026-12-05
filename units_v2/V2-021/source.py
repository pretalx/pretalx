  53 | @transaction.atomic
  54 | def post_create_event(event, *, user, deadline=None, display_settings=None):
  55 |     if deadline is not None:
  56 |         event.cfp.deadline = deadline.replace(tzinfo=event.tz)
  57 |         event.cfp.save()
  58 | 
  59 |     if display_settings:
  60 |         changed = False
  61 |         for key, value in display_settings.items():
  62 |             if value:
  63 |                 event.display_settings[key] = value
  64 |                 changed = True
  65 |         if changed:
  66 |             event.save(update_fields=["display_settings"])
  67 | 
  68 |     if event.logo:
  69 |         event.process_image("logo")
  70 | 
  71 |     has_control_rights = user.teams.filter(
  72 |         organiser=event.organiser,
  73 |         all_events=True,
  74 |         can_change_event_settings=True,
  75 |         can_change_submissions=True,
  76 |     ).exists()
  77 |     if not has_control_rights:
  78 |         team = event.organiser.teams.create(
  79 |             name=_("Team {event.name}").format(event=event),
  80 |             can_change_event_settings=True,
  81 |             can_change_submissions=True,
  82 |         )
  83 |         team.members.add(user)
  84 |         team.limit_events.add(event)
