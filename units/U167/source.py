  96 |     def __init__(
  97 |         self,
  98 |         *args,
  99 |         event=None,
 100 |         submission=None,
 101 |         form_renderer=None,
 102 |         standalone=False,
 103 |         **kwargs,
 104 |     ):
 105 |         self.created_profile = False
 106 |         super().__init__(*args, **kwargs)
 107 |         self.event = event
 108 |         self.submission = submission
 109 |         self.standalone = standalone
 110 |         self.fields["speaker"].widget.remote_url = event.orga_urls.speaker_search
 111 |         if standalone:
 112 |             self.fields["speaker"].widget.attrs["data-existing-selectable"] = "false"
 113 |             self.fields["speaker"].widget.attrs["data-existing-note"] = _(
 114 |                 "This speaker already exists."
 115 |             )
 116 |             self.fields["send_invite"].initial = True
 117 |         if not event.named_locales or len(event.named_locales) < 2:
 118 |             self.fields.pop("locale")
 119 |         else:
 120 |             self.fields["locale"].choices = event.named_locales
 121 |             self.fields["locale"].initial = event.locale
 122 |         self.invite_role = (
 123 |             MailTemplateRoles.STANDALONE_SPEAKER_INVITE
 124 |             if standalone
 125 |             else MailTemplateRoles.NEW_SPEAKER_INVITE
 126 |         )
 127 |         self.invite_template = mail_template_by_role(event, self.invite_role)
 128 |         if not self.is_bound:
 129 |             initial = self.invite_template_variants.get(
 130 |                 event.locale
 131 |             ) or self._render_invite(event.locale)
 132 |             self.fields["invite_subject"].initial = initial["subject"]
 133 |             self.fields["invite_text"].initial = initial["text"]
