 284 |     def clean_additional_speaker(self):
 285 |         emails = self.cleaned_data.get("additional_speaker", [])
 286 |         if not emails:
 287 |             return emails
 288 |         if not self.instance._state.adding:
 289 |             # An email already pending must not be counted again as a new
 290 |             # invitation when the user re-submits a draft whose form still
 291 |             # carries the address.
 292 |             already_invited = {
 293 |                 e.lower()
 294 |                 for e in self.instance.invitations.values_list("email", flat=True)
 295 |             }
 296 |             new_count = sum(1 for e in emails if e.lower() not in already_invited)
 297 |             current = self.instance.speakers.count()
 298 |             pending = self.instance.invitations.count()
 299 |         else:
 300 |             # An unsaved proposal has the submitter as its first speaker.
 301 |             new_count = len(emails)
 302 |             current = 1
 303 |             pending = 0
 304 |         if new_count:
 305 |             validate_speakers_within_limit(
 306 |                 self.event, current=current, pending=pending, additional=new_count
 307 |             )
 308 |         return emails
