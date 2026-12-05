 135 |     def _render_invite(self, locale):
 136 |         context_kwargs = {"event": self.event}
 137 |         if self.submission:
 138 |             context_kwargs["submission"] = self.submission
 139 |         with override(locale):
 140 |             context = get_mail_context(**context_kwargs)
 141 |             return {
 142 |                 "subject": str(
 143 |                     format_map(
 144 |                         str(self.invite_template.subject),
 145 |                         context,
 146 |                         raise_on_missing=False,
 147 |                     )
 148 |                 ),
 149 |                 "text": str(
 150 |                     format_map(
 151 |                         str(self.invite_template.text), context, raise_on_missing=False
 152 |                     )
 153 |                 ),
 154 |             }
