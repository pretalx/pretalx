  22 |     def validate_subject(self, value):
  23 |         template = self.instance or MailTemplate(event=self.event)
  24 |         validate_text_placeholders(value, placeholders_for_template(template))
  25 |         return value
