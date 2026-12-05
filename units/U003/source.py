 320 |     def __init__(self, event, anonymise=False, **kwargs):
 321 |         self.event = event
 322 |         initial_slot = {}
 323 |         instance = kwargs.get("instance")
 324 |         if instance and not instance._state.adding:
 325 |             slot = (
 326 |                 instance.slots.filter(schedule__version__isnull=True)
 327 |                 .select_related("room")
 328 |                 .filter(start__isnull=False)
 329 |                 .order_by("start")
 330 |                 .first()
 331 |             )
 332 |             if slot:
 333 |                 initial_slot = {
 334 |                     "room": slot.room,
 335 |                     "start": slot.local_start,
 336 |                     "end": slot.local_end,
 337 |                 }
 338 |         if anonymise:
 339 |             kwargs.pop("initial", None)
 340 |             initial = {}
 341 |             instance = kwargs.pop("instance", None)
 342 |             previous_data = instance.anonymised or {}
 343 |             for key in self._meta.fields:
 344 |                 initial[key] = (
 345 |                     previous_data.get(key) or getattr(instance, key, None) or ""
 346 |                 )
 347 |                 if hasattr(initial[key], "all"):  # Tags, for the moment
 348 |                     initial[key] = initial[key].all()
 349 |             kwargs["initial"] = initial
 350 |         kwargs["initial"] = kwargs.get("initial") or {}
 351 |         kwargs["initial"].update(initial_slot)
 352 |         super().__init__(**kwargs)
 353 |         if "submission_type" in self.fields:
 354 |             self.fields["submission_type"].queryset = self.event.submission_types.all()
 355 |         if not self.event.tags.exists():
 356 |             self.fields.pop("tags", None)
 357 |         elif "tags" in self.fields:
 358 |             self.fields["tags"].queryset = self.event.tags.all()
 359 |             self.fields["tags"].required = False
 360 | 
 361 |         if self.instance._state.adding and not anonymise:
 362 |             state_field = self.fields["state"]
 363 |             state_field.choices = [
 364 |                 choice
 365 |                 for choice in state_field.choices
 366 |                 if choice[0] != SubmissionStates.DRAFT
 367 |             ]
 368 |             state_field.initial = SubmissionStates.SUBMITTED
 369 |         else:
 370 |             self.fields.pop("state", None)
 371 |         if (
 372 |             self.instance._state.adding
 373 |             or self.instance.state in SubmissionStates.accepted_states
 374 |         ):
 375 |             self.fields["room"] = forms.ModelChoiceField(
 376 |                 required=False,
 377 |                 queryset=event.rooms.visible(),
 378 |                 label=TalkSlot._meta.get_field("room").verbose_name,
 379 |                 initial=initial_slot.get("room"),
 380 |                 widget=EnhancedSelect,
 381 |             )
 382 |             self.fields["start"] = DateTimeField(
 383 |                 required=False,
 384 |                 label=TalkSlot._meta.get_field("start").verbose_name,
 385 |                 widget=HtmlDateTimeInput,
 386 |                 initial=initial_slot.get("start"),
 387 |             )
 388 |             self.fields["end"] = DateTimeField(
 389 |                 required=False,
 390 |                 label=TalkSlot._meta.get_field("end").verbose_name,
 391 |                 widget=HtmlDateTimeInput,
 392 |                 initial=initial_slot.get("end"),
 393 |             )
 394 |         if "abstract" in self.fields:
 395 |             self.fields["abstract"].widget.attrs["rows"] = 2
 396 |         if not event.get_feature_flag("present_multiple_times"):
 397 |             self.fields.pop("slot_count", None)
 398 |         if not event.has_active_tracks:
 399 |             self.fields.pop("track", None)
 400 |         elif "track" in self.fields:
 401 |             self.fields["track"].queryset = event.tracks.all()
 402 |         if "content_locale" in self.fields:
 403 |             if len(event.content_locales) == 1:
 404 |                 self.fields.pop("content_locale")
 405 |             else:
 406 |                 self.fields["content_locale"].choices = self.event.named_content_locales
 407 |         # If duration is not required, point out that the default is the session type's duration,
 408 |         # but only if there is more than one session type, because otherwise users will be
 409 |         # confused what that is.
 410 |         if (
 411 |             "duration" in self.fields
 412 |             and not self.fields["duration"].required
 413 |             and "submission_type" in self.fields
 414 |             and len(self.fields["submission_type"].queryset) > 1
 415 |         ):
 416 |             self.fields["duration"].help_text += " " + str(phrases.base.duration_help)
 417 |         self._configure_attendee_signup_required()
