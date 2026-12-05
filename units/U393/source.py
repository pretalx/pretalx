 261 | def question_scope_filters(context):
 262 |     return [
 263 |         QuestionRoleFilter(
 264 |             name="role",
 265 |             label=_("Recipients"),
 266 |             choices=[
 267 |                 FilterChoice("accepted", _("Accepted or confirmed speakers")),
 268 |                 FilterChoice("confirmed", _("Confirmed speakers")),
 269 |             ],
 270 |             empty_label=phrases.base.all_choices,
 271 |         ),
 272 |         ModelChoiceFilter(
 273 |             name="track",
 274 |             label=_("Track"),
 275 |             empty_label=_("All tracks"),
 276 |             queryset=lambda bound: (
 277 |                 bound.event.tracks.all() if bound.event.has_active_tracks else []
 278 |             ),
 279 |         ),
 280 |         ModelChoiceFilter(
 281 |             name="submission_type",
 282 |             label=_("Session type"),
 283 |             empty_label=_("All session types"),
 284 |             color_field="",
 285 |             queryset=lambda bound: bound.event.submission_types.all(),
 286 |         ),
 287 |     ]
