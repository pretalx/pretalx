 473 | @receiver(activitylog_display)
 474 | def default_activitylog_display(sender: Event, activitylog: ActivityLog, **kwargs):
 475 |     if templated_entry := TEMPLATE_LOG_NAMES.get(activitylog.action_type):
 476 |         message = str(templated_entry)
 477 |         # Check if all placeholders are present in activitylog.data
 478 |         placeholders = {v[1] for v in string.Formatter().parse(message) if v[1]}
 479 |         if isinstance(activitylog.data, dict) and placeholders <= set(
 480 |             activitylog.data.keys()
 481 |         ):
 482 |             return message.format(**activitylog.data)
 483 |     action_type = LOG_ALIASES.get(activitylog.action_type, activitylog.action_type)
 484 |     return LOG_NAMES.get(action_type)
