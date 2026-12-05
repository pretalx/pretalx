 191 |     def __init__(self, *args, **kwargs):
 192 |         self.is_administrator = kwargs.pop("is_administrator", False)
 193 |         super().__init__(*args, **kwargs)
 194 |         site_url = f"<code>{settings.SITE_HOST}</code>"
 195 |         self.fields["custom_domain"].help_text += ". " + _(
 196 |             "Make sure to point a CNAME record from your domain to {site_url}."
 197 |         ).format(site_url=site_url)
 198 |         self.initial["locales"] = self.instance.locales
 199 |         self.initial["content_locales"] = self.instance.content_locales
 200 |         self.fields["show_featured"].help_text = (
 201 |             str(self.fields["show_featured"].help_text)
 202 |             + " "
 203 |             + str(_("You can find the page <a {href}>here</a>.")).format(
 204 |                 href=f'href="{self.instance.urls.featured}"'
 205 |             )
 206 |         )
 207 |         if self.instance.get_feature_flag("show_featured") == "never":
 208 |             del self.fields["featured_sessions_text"]
 209 |         if self.instance.custom_domain:
 210 |             self.fields["slug"].widget.addon_before = f"{self.instance.custom_domain}/"
 211 |         if not self.is_administrator:
 212 |             self.fields["slug"].disabled = True
 213 |             self.fields["slug"].help_text = _(
 214 |                 "Please contact your administrator if you need to change the short name of your event."
 215 |             )
 216 |         self.fields["date_to"].help_text = _(
 217 |             "Any sessions you have scheduled already will be moved if you change the event dates. You will have to release a new schedule version to notify all speakers."
 218 |         )
 219 |         self.fields["locales"].choices = [
 220 |             choice
 221 |             for choice in settings.LANGUAGES
 222 |             if settings.LANGUAGES_INFORMATION[choice[0]].get("visible", True)
 223 |             or choice[0] in self.instance.plugin_locales
 224 |         ]
 225 |         self.fields["content_locales"].choices = self.instance.available_content_locales
 226 | 
 227 |         fonts = get_fonts(self.instance)
 228 |         if fonts:
 229 |             default = pgettext_lazy("default choice in a menu", "Default")
 230 |             font_choices = [("", f"Titillium Web ({default})")]
 231 |             font_choices += sorted([(name, name) for name in fonts], key=lambda c: c[0])
 232 |             text_font_choices = [("", f"Muli ({default})")]
 233 |             text_font_choices += sorted(
 234 |                 [(name, name) for name in fonts], key=lambda c: c[0]
 235 |             )
 236 |             self.fields["heading_font"].choices = font_choices
 237 |             self.fields["heading_font"].widget = FontSelect(
 238 |                 fonts=fonts, choices=font_choices, default_font="Titillium Web"
 239 |             )
 240 |             self.fields["text_font"].choices = text_font_choices
 241 |             self.fields["text_font"].widget = FontSelect(
 242 |                 fonts=fonts, choices=text_font_choices, default_font="Muli"
 243 |             )
 244 |         else:
 245 |             del self.fields["heading_font"]
 246 |             del self.fields["text_font"]
 247 | 
 248 |         self._init_attendee_signup_fields()
