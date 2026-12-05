 312 |     def get_queryset(self):
 313 |         if not self.event:
 314 |             return self.queryset
 315 | 
 316 |         if self.is_orga:
 317 |             queryset = TalkSlot.objects.filter(schedule__event=self.event)
 318 |         else:
 319 |             queryset = public_talk_slots(self.event)
 320 |         queryset = queryset.select_related("room", "schedule")
 321 |         expand = self.request.query_params.get("expand", "")
 322 |         submission_expanded = any(
 323 |             f.strip() == "submission" or f.strip().startswith("submission.")
 324 |             for f in expand.split(",")
 325 |         )
 326 |         if self.action == "list":
 327 |             submission_qs = Submission.objects.all()
 328 |             if not submission_expanded:
 329 |                 submission_qs = submission_qs.only(
 330 |                     "code", "duration", "submission_type", "event"
 331 |                 )
 332 |             else:
 333 |                 submission_qs = submission_qs.select_related(
 334 |                     "event", "submission_type", "track"
 335 |                 )
 336 |             queryset = queryset.prefetch_related(
 337 |                 Prefetch("submission", queryset=submission_qs),
 338 |                 "submission__event",
 339 |                 "schedule__event",
 340 |             )
 341 |         else:
 342 |             queryset = queryset.select_related(
 343 |                 "submission",
 344 |                 "submission__event",
 345 |                 "submission__submission_type",
 346 |                 "submission__track",
 347 |                 "schedule__event",
 348 |             )
 349 | 
 350 |         if submission_expanded:
 351 |             queryset = queryset.prefetch_related(
 352 |                 sorted_speakers_prefetch("submission__"),
 353 |                 "submission__tags",
 354 |                 "submission__resources",
 355 |             )
 356 |         if fields := self.check_expanded_fields(
 357 |             "submission.track", "submission.submission_type"
 358 |         ):
 359 |             fields = [f.replace(".", "__") for f in fields]
 360 |             if self.action == "list":
 361 |                 queryset = queryset.prefetch_related(*fields)
 362 |             else:
 363 |                 queryset = queryset.select_related(*fields)
 364 | 
 365 |         if self.action != "list":
 366 |             return queryset
 367 | 
 368 |         # In the list view, fall back to filtering by current schedule if there is no
 369 |         # other filter present.
 370 |         # If there is no current schedule, that means an empty response.
 371 |         filter_params = self.filterset_class.get_fields().keys()
 372 |         is_any_filter_active = any(
 373 |             param in self.request.query_params for param in filter_params
 374 |         )
 375 | 
 376 |         if not is_any_filter_active:
 377 |             queryset = queryset.filter(schedule=self.event.current_schedule)
 378 | 
 379 |         return queryset
