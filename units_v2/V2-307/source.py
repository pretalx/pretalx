 102 |     def clean(self):
 103 |         # Centralised here so both the modelform and the API serializer
 104 |         # (which calls full_clean via the serializer base mixin) catch
 105 |         # markdown links with empty hrefs.
 106 |         from pretalx.mail.domain.placeholders import placeholders_for_template  # noqa: PLC0415 -- thin method
 107 | 
 108 |         super().clean()
 109 |         if not self.text or not self.event_id:
 110 |             return
 111 |         try:
 112 |             validate_text_no_empty_links(
 113 |                 self.text, placeholders_for_template(self), self.event
 114 |             )
 115 |         except ValidationError as exc:
 116 |             raise ValidationError({"text": exc.messages}) from exc
