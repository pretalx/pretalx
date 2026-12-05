  29 | @register()
  30 | def check_celery(app_configs, **kwargs):
  31 |     if app_configs:
  32 |         return []
  33 |     if settings.CELERY_TASK_ALWAYS_EAGER:
  34 |         # Eager mode is fine in development and tests; production deployments
  35 |         # are caught by check_celery_required (deploy=True).
  36 |         return []
  37 | 
  38 |     errors = []
  39 |     if not settings.CELERY_RESULT_BACKEND:
  40 |         errors.append(
  41 |             CheckMessage(
  42 |                 level=ERROR,
  43 |                 msg="Celery is used, but no results backend is configured!",
  44 |                 hint=f"{CONFIG_HINT}#the-celery-section",
  45 |                 id="pretalx.E001",
  46 |             )
  47 |         )
  48 |     else:
  49 |         try:
  50 |             client = app.broker_connection().channel().client
  51 |             client.llen(
  52 |                 "celery"
  53 |             )  # pragma: no cover — requires a running message broker
  54 |         except OSError as e:
  55 |             # Only warning, as the task runner may just still be starting up
  56 |             errors.append(
  57 |                 CheckMessage(
  58 |                     level=WARNING,
  59 |                     msg="Could not connect to celery broker",
  60 |                     hint=str(e),
  61 |                     id="pretalx.W002",
  62 |                 )
  63 |             )
  64 |     return errors
