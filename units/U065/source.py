 314 |     def get_context_data(self, **kwargs):
 315 |         # Tiles can have priorities
 316 |         # Priorities are meant to be between 0 and 100
 317 |         # 0 is the first tile, the go-live tile
 318 |         # 100+ is whatever can go to the very end
 319 |         # actions should be between 10 and 30
 320 |         # general stats start at 50
 321 |         result = super().get_context_data(**kwargs)
 322 |         event = self.request.event
 323 |         _now = now()
 324 |         today = _now.date()
 325 |         can_change_settings = self.request.user.has_perm("event.update_event", event)
 326 |         can_change_submissions = self.request.user.has_perm(
 327 |             "submission.orga_update_submission", event
 328 |         )
 329 |         result["tiles"] = self.get_cfp_tiles(
 330 |             _now, can_change_submissions=can_change_submissions
 331 |         )
 332 |         if today < event.date_from:
 333 |             days = (event.date_from - today).days
 334 |             result["tiles"].append(
 335 |                 {
 336 |                     "large": days,
 337 |                     "small": ngettext_lazy(
 338 |                         "day until event start", "days until event start", days
 339 |                     ),
 340 |                     "priority": 10,
 341 |                 }
 342 |             )
 343 |         elif today > event.date_to:
 344 |             days = (today - event.date_to).days
 345 |             result["tiles"].append(
 346 |                 {
 347 |                     "large": days,
 348 |                     "small": ngettext_lazy(
 349 |                         "day since event end", "days since event end", days
 350 |                     ),
 351 |                     "priority": 80,
 352 |                 }
 353 |             )
 354 |         elif event.date_to != event.date_from:
 355 |             result["running_day"] = (today - event.date_from).days + 1
 356 |             result["running_day_total"] = (event.date_to - event.date_from).days + 1
 357 | 
 358 |         talk_count = event.talks.count()
 359 |         accepted_count = event.submissions.filter(
 360 |             state=SubmissionStates.ACCEPTED
 361 |         ).count()
 362 |         confirmed_count = event.submissions.filter(
 363 |             state=SubmissionStates.CONFIRMED
 364 |         ).count()
 365 |         rejected_submission_count = event.submissions.filter(
 366 |             state=SubmissionStates.REJECTED
 367 |         ).count()
 368 |         submission_count = event.submissions.count()
 369 |         pending_state_submissions = event.submissions.filter(
 370 |             pending_state__isnull=False
 371 |         ).count()
 372 |         if talk_count or accepted_count:
 373 |             result["tiles"].append(
 374 |                 {
 375 |                     # Don’t show 0 here for events that do not use the scheduling
 376 |                     # component, instead show accepted + confirmed
 377 |                     "large": talk_count or (accepted_count + confirmed_count),
 378 |                     "small": ngettext_lazy("session", "sessions", talk_count),
 379 |                     "url": event.orga_urls.submissions
 380 |                     + f"?state={SubmissionStates.ACCEPTED}&state={SubmissionStates.CONFIRMED}",
 381 |                     "priority": 55,
 382 |                     "legend": [
 383 |                         {
 384 |                             "count": confirmed_count,
 385 |                             "label": _("confirmed"),
 386 |                             "color": "success",
 387 |                             "url": event.orga_urls.submissions
 388 |                             + f"?state={SubmissionStates.CONFIRMED}",
 389 |                         },
 390 |                         {
 391 |                             "count": accepted_count,
 392 |                             "label": _("unconfirmed"),
 393 |                             "color": "danger" if accepted_count else "neutral",
 394 |                             "url": event.orga_urls.submissions
 395 |                             + f"?state={SubmissionStates.ACCEPTED}",
 396 |                         },
 397 |                     ],
 398 |                 }
 399 |             )
 400 |         if submission_count:
 401 |             result["tiles"].append(
 402 |                 {
 403 |                     "large": submission_count,
 404 |                     "small": ngettext_lazy("proposal", "proposals", submission_count),
 405 |                     "url": event.orga_urls.submissions,
 406 |                     "priority": 60,
 407 |                     "legend": [
 408 |                         {
 409 |                             "count": accepted_count + confirmed_count,
 410 |                             "label": _("accepted"),
 411 |                             "color": "success",
 412 |                             "url": event.orga_urls.submissions
 413 |                             + f"?state={SubmissionStates.ACCEPTED}&state={SubmissionStates.CONFIRMED}",
 414 |                         },
 415 |                         {
 416 |                             "count": rejected_submission_count,
 417 |                             "label": _("rejected"),
 418 |                             "color": "neutral",
 419 |                             "url": event.orga_urls.submissions
 420 |                             + f"?state={SubmissionStates.REJECTED}",
 421 |                         },
 422 |                     ],
 423 |                 }
 424 |             )
 425 |         speaker_count = event.speakers.count()
 426 |         if speaker_count:
 427 |             result["tiles"].append(
 428 |                 {
 429 |                     "large": speaker_count,
 430 |                     "small": ngettext_lazy("speaker", "speakers", speaker_count),
 431 |                     "url": event.orga_urls.speakers + "?role=speaker",
 432 |                     "priority": 56,
 433 |                 }
 434 |             )
 435 |         else:
 436 |             submitter_count = submitters_for_event(event, include_bare=True).count()
 437 |             result["tiles"].append(
 438 |                 {
 439 |                     "large": submitter_count,
 440 |                     "small": ngettext_lazy("submitter", "submitters", submitter_count),
 441 |                     "url": event.orga_urls.speakers,
 442 |                     "priority": 60,
 443 |                 }
 444 |             )
 445 |         count = event.queued_mails.filter(state=QueuedMailStates.SENT).count()
 446 |         result["tiles"].append(
 447 |             {
 448 |                 "large": count,
 449 |                 "small": ngettext_lazy("sent email", "sent emails", count),
 450 |                 "url": event.orga_urls.sent_mails,
 451 |                 "priority": 80,
 452 |             }
 453 |         )
 454 |         result["tiles"] += self.get_review_tiles()
 455 |         result["tiles"] += self.get_plugin_tiles()
 456 |         result["tiles"].sort(key=lambda tile: tile.get("priority") or 100)
 457 |         result["activation_blockers"] = (
 458 |             activation_blockers(event, check=True, request=self.request)[0]
 459 |             if can_change_settings and not event.is_public
 460 |             else []
 461 |         )
 462 |         result["attention_items"] = self.get_attention_items(
 463 |             can_change_settings,
 464 |             {"pending": pending_state_submissions, "accepted": accepted_count},
 465 |         )
 466 |         return result
