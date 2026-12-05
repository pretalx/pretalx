  63 | @app.task(name="pretalx.common.update_check")
  64 | @scopes_disabled()
  65 | def update_check():
  66 |     gs = GlobalSettings()
  67 | 
  68 |     if not gs.settings.update_check_enabled:
  69 |         return
  70 | 
  71 |     if not gs.settings.update_check_id:
  72 |         gs.settings.set("update_check_id", uuid.uuid4().hex)
  73 | 
  74 |     if "runserver" in sys.argv or "devserver" in sys.argv:
  75 |         gs.settings.set("update_check_last", now())
  76 |         gs.settings.set("update_check_result", {"error": "development"})
  77 |         return
  78 | 
  79 |     check_payload = {
  80 |         "id": gs.settings.update_check_id,
  81 |         "version": pretalx_version,
  82 |         "python_version": get_python_version(),
  83 |         "database": get_database_info(),
  84 |         "events": {
  85 |             "total": Event.objects.count(),
  86 |             "public": Event.objects.filter(is_public=True).count(),
  87 |         },
  88 |         "plugins": [
  89 |             {"name": plugin.module, "version": plugin.version}
  90 |             for plugin in get_all_plugins()
  91 |         ],
  92 |     }
  93 |     try:
  94 |         response = urllib3.request(
  95 |             "POST",
  96 |             "https://pretalx.com/.update_check/",
  97 |             json=check_payload,
  98 |             timeout=30,
  99 |             retries=False,
 100 |         )
 101 |     except urllib3.exceptions.HTTPError:
 102 |         gs.settings.set("update_check_last", now())
 103 |         gs.settings.set("update_check_result", {"error": "unavailable"})
 104 |         return
 105 | 
 106 |     gs.settings.set("update_check_last", now())
 107 |     if response.status != 200:
 108 |         gs.settings.set("update_check_result", {"error": "http_error"})
 109 |         return
 110 | 
 111 |     rdata = response.json()
 112 |     update_available = rdata["version"]["updatable"] or any(
 113 |         plugin["updatable"] for plugin in rdata["plugins"].values()
 114 |     )
 115 |     gs.settings.set("update_check_result_warning", update_available)
 116 |     if update_available and rdata != gs.settings.update_check_result:
 117 |         send_update_notification_email()
 118 |     gs.settings.set("update_check_result", rdata)
