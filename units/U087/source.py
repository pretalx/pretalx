 118 | @register(deploy=True)
 119 | def check_system_email(app_configs, **kwargs):
 120 |     if app_configs:
 121 |         return []
 122 |     errors = []
 123 |     mail_options = settings.MAILERS.get("default", {}).get("OPTIONS")
 124 |     fields = {}
 125 |     if mail_options is not None:
 126 |         fields["mail.host"] = mail_options.get("host")
 127 |         fields["mail.port"] = mail_options.get("port")
 128 |     fields["mail.from"] = settings.MAIL_FROM
 129 |     missing_fields = [name for name, value in fields.items() if not value]
 130 |     if missing_fields:
 131 |         fields = ", ".join(missing_fields)
 132 |         errors.append(
 133 |             CheckMessage(
 134 |                 level=WARNING,
 135 |                 msg=f"Missing email configuration: {fields}",
 136 |                 hint=f"{CONFIG_HINT}#the-mail-section",
 137 |                 id="pretalx.W003",
 138 |             )
 139 |         )
 140 |     if mail_options and mail_options.get("use_tls") and mail_options.get("use_ssl"):
 141 |         errors.append(
 142 |             CheckMessage(
 143 |                 level=ERROR,
 144 |                 msg="Both mail.tls and mail.ssl are set, but only one of the two may be set.",
 145 |                 hint=f"{CONFIG_HINT}#the-mail-section",
 146 |                 id="pretalx.E002",
 147 |             )
 148 |         )
 149 |     if settings.MAIL_FROM and "@" not in parseaddr(settings.MAIL_FROM)[1]:
 150 |         errors.append(
 151 |             CheckMessage(
 152 |                 level=ERROR,
 153 |                 msg="MAIL_FROM is set but does not contain a valid email address.",
 154 |                 hint=f"{CONFIG_HINT}#the-mail-section",
 155 |                 id="pretalx.E003",
 156 |             )
 157 |         )
 158 |     return errors
