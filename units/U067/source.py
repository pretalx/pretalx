 419 |     def _configure_attendee_signup_required(self):
 420 |         if not self.event.get_feature_flag("attendee_signup"):
 421 |             self.fields.pop("attendee_signup_required", None)
 422 |             return
 423 |         field = self.fields.get("attendee_signup_required")
 424 |         if not field:
 425 |             return
 426 |         required_label = _("Requires signup")
 427 |         not_required_label = _("No signup")
 428 |         track = self.instance.track if self.instance.track_id else None
 429 |         submission_type = (
 430 |             self.instance.submission_type if self.instance.submission_type_id else None
 431 |         )
 432 |         inherited_default = bool(track and track.attendee_signup_required) or bool(
 433 |             submission_type and submission_type.attendee_signup_required
 434 |         )
 435 |         empty_label = _("Default (currently: {value})").format(
 436 |             value=required_label if inherited_default else not_required_label
 437 |         )
 438 |         field.choices = [
 439 |             ("unknown", empty_label),
 440 |             ("true", required_label),
 441 |             ("false", not_required_label),
 442 |         ]
 443 |         if (
 444 |             not self.instance._state.adding
 445 |             and self.instance.attendee_signup_required is True
 446 |         ):
 447 |             self.initial["attendee_signup_required"] = "true"
 448 |         elif (
 449 |             not self.instance._state.adding
 450 |             and self.instance.attendee_signup_required is False
 451 |         ):
 452 |             self.initial["attendee_signup_required"] = "false"
 453 |         else:
 454 |             self.initial["attendee_signup_required"] = "unknown"
