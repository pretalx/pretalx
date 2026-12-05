 385 |     def patch(self, request, event, pk):
 386 |         talk = self.get_object()
 387 |         data = json.loads(request.body.decode())
 388 |         if data.get("start"):
 389 |             pk = data.get("room") or getattr(talk.room, "pk", None)
 390 |             room = request.event.rooms.visible().filter(pk=pk).first()
 391 |             if not room:
 392 |                 return JsonResponse({"error": "Room unavailable."}, status=400)
 393 |             move_slot(
 394 |                 talk,
 395 |                 dt.datetime.fromisoformat(data["start"]),
 396 |                 room=room,
 397 |                 end=dt.datetime.fromisoformat(data["end"]) if data.get("end") else None,
 398 |                 duration=int(data["duration"]) if data.get("duration") else None,
 399 |             )
 400 |             if not talk.submission:
 401 |                 new_description = LazyI18nString(data.get("title", ""))
 402 |                 if str(new_description):
 403 |                     talk.description = new_description
 404 |                     talk.save(update_fields=["description", "updated"])
 405 |             talk = self.get_object()
 406 |         else:
 407 |             unschedule_slot(talk)
 408 | 
 409 |         with_speakers = self.request.event.cfp.request_availabilities
 410 |         warnings = get_talk_warnings(talk.schedule, talk, with_speakers=with_speakers)
 411 |         task_update_unreleased_schedule_changes.apply_async(
 412 |             kwargs={"event": request.event.slug}
 413 |         )
 414 | 
 415 |         return JsonResponse(serialize_slot(talk, warnings=warnings))
