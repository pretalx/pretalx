  35 | def active_schedule_pks(event):
  36 |     pks = [event.wip_schedule.pk]
  37 |     if current_schedule := event.current_schedule:
  38 |         pks.append(current_schedule.pk)
  39 |     return pks
