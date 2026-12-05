  92 |     def clean(self):
  93 |         data = self.cleaned_data
  94 |         password = data.get("smtp_password")
  95 |         if password == ENCRYPTED_PASSWORD_PLACEHOLDER or (
  96 |             not password and data.get("smtp_username")
  97 |         ):
  98 |             data["smtp_password"] = self.stored_password
  99 | 
 100 |         if not data.get("smtp_use_custom"):
 101 |             # We don't need to validate all the rest when we don't use a custom email server
 102 |             return data
 103 | 
 104 |         if not data.get("smtp_host"):
 105 |             self.add_error(
 106 |                 "smtp_host",
 107 |                 ValidationError(
 108 |                     self.fields["smtp_host"].error_messages["required"], code="required"
 109 |                 ),
 110 |             )
 111 |         if not data.get("mail_from"):
 112 |             self.add_error(
 113 |                 "mail_from",
 114 |                 ValidationError(
 115 |                     _(
 116 |                         "You have to provide a sender address if you use a custom SMTP server."
 117 |                     )
 118 |                 ),
 119 |             )
 120 |         if data.get("smtp_use_tls") and data.get("smtp_use_ssl"):
 121 |             self.add_error(
 122 |                 "smtp_use_tls",
 123 |                 ValidationError(
 124 |                     _(
 125 |                         "You can activate either SSL or STARTTLS security, but not both at the same time."
 126 |                     )
 127 |                 ),
 128 |             )
 129 |         uses_encryption = data.get("smtp_use_tls") or data.get("smtp_use_ssl")
 130 |         localhost_names = [
 131 |             "127.0.0.1",
 132 |             "::1",
 133 |             "[::1]",
 134 |             "localhost",
 135 |             "localhost.localdomain",
 136 |         ]
 137 |         if not uses_encryption and data.get("smtp_host") not in localhost_names:
 138 |             self.add_error(
 139 |                 "smtp_host",
 140 |                 ValidationError(
 141 |                     _(
 142 |                         "You have to activate either SSL or STARTTLS security if you use a non-local mailserver due to data protection reasons. "
 143 |                         "Your administrator can add an instance-wide bypass. If you use this bypass, please also adjust your Privacy Policy."
 144 |                     )
 145 |                 ),
 146 |             )
