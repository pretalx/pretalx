 102 | @register(deploy=True)
 103 | def check_admin_email(app_configs, **kwargs):
 104 |     if app_configs:
 105 |         return []
 106 |     if not settings.ADMINS:
 107 |         return [
 108 |             CheckMessage(
 109 |                 level=INFO,
 110 |                 msg="You have not admin contact address configured and will not receive errors via email.",
 111 |                 hint=f"{CONFIG_HINT}#the-logging-section",
 112 |                 id="pretalx.I002",
 113 |             )
 114 |         ]
 115 |     return []
