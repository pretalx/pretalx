 250 |     def _init_attendee_signup_fields(self):
 251 |         self.fields[
 252 |             "attendee_signup_types"
 253 |         ].queryset = self.instance.submission_types.all()
 254 |         self.initial["attendee_signup_types"] = list(
 255 |             self.instance.submission_types.filter(
 256 |                 attendee_signup_required=True
 257 |             ).values_list("pk", flat=True)
 258 |         )
 259 | 
 260 |         if not self.instance.get_feature_flag("use_tracks"):
 261 |             del self.fields["attendee_signup_tracks"]
 262 |         else:
 263 |             self.fields["attendee_signup_tracks"].queryset = self.instance.tracks.all()
 264 |             self.initial["attendee_signup_tracks"] = list(
 265 |                 self.instance.tracks.filter(attendee_signup_required=True).values_list(
 266 |                     "pk", flat=True
 267 |                 )
 268 |             )
