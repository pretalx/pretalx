 232 |     @cached_property
 233 |     def frab_slug(self):
 234 |         title = re.sub(WHITESPACE_REGEX, "-", self.submission.title)
 235 |         title = title.lower()
 236 |         title = unicodedata.normalize("NFD", title).encode("ASCII", "ignore").decode()
 237 |         title = re.sub(FRAB_SLUG_REGEX, "", title)
 238 |         title = title.strip("-")
 239 |         if title:
 240 |             return f"{self.event.slug}-{self.submission.pk}{self.id_suffix}-{title}"
 241 |         return f"{self.event.slug}-{self.submission.pk}{self.id_suffix}"
