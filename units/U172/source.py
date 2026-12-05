 311 |     def post(self, request, event):
 312 |         data = json.loads(request.body.decode())
 313 |         start = (
 314 |             dt.datetime.fromisoformat(data.get("start"))
 315 |             if data.get("start")
 316 |             else request.event.datetime_from
 317 |         )
 318 |         end = dt.datetime.fromisoformat(data["end"]) if data.get("end") else None
 319 |         duration = int(data["duration"]) if data.get("duration") else None
 320 |         room = data.get("room")
 321 |         room = room.get("id") if isinstance(room, dict) else room
 322 |         if room:
 323 |             room = request.event.rooms.visible().filter(pk=room).first()
 324 |         if not room:
 325 |             return JsonResponse({"error": "Room unavailable."}, status=400)
 326 |         slot = create_slot(
 327 |             schedule=request.event.wip_schedule,
 328 |             room=room,
 329 |             slot_type=data.get("slot_type", "break"),
 330 |             start=start,
 331 |             end=end,
 332 |             duration=duration,
 333 |             description=LazyI18nString(data.get("title")),
 334 |         )
 335 |         task_update_unreleased_schedule_changes.apply_async(
 336 |             kwargs={"event": request.event.slug}
 337 |         )
 338 |         return JsonResponse(serialize_break(slot))
