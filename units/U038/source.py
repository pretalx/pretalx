 352 |     @cached_property
 353 |     def editable(self) -> bool:
 354 |         """
 355 |         Checks if the speaker is currently allowed to edit the submission.
 356 |         """
 357 |         try:
 358 |             event = self.event
 359 |         except ObjectDoesNotExist:
 360 |             # Unsaved submissions can always be edited
 361 |             return True
 362 |         deadline = self.submission_type.deadline or event.cfp.deadline
 363 |         deadline_open = (not deadline) or now() <= deadline
 364 | 
 365 |         if self.state == SubmissionStates.DRAFT:
 366 |             # We have to check if we comply with the standard submission requirements if
 367 |             # we are in a draft state, as drafts should only be editable when they could
 368 |             # also be submitted.
 369 |             # For existing drafts with access codes, we ignore the redemption count
 370 |             # since the code was already redeemed when creating the draft.
 371 |             access_code = (
 372 |                 self.access_code
 373 |                 if (self.access_code and self.access_code.time_valid)
 374 |                 else None
 375 |             )
 376 |             if (self.track and self.track.requires_access_code) and not access_code:
 377 |                 return False
 378 |             if self.submission_type.requires_access_code and not access_code:
 379 |                 return False
 380 | 
 381 |             # We are not missing an access code, so we can just check if we hit the
 382 |             # deadline or can ignore it safely
 383 |             return bool(deadline_open or access_code)
 384 | 
 385 |         if not event.get_feature_flag("speakers_can_edit_submissions"):
 386 |             return False
 387 | 
 388 |         if self.state == SubmissionStates.SUBMITTED:
 389 |             return deadline_open or (
 390 |                 event.active_review_phase
 391 |                 and event.active_review_phase.speakers_can_change_submissions
 392 |             )
 393 |         return self.state in SubmissionStates.accepted_states
