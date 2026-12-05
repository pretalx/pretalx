 358 |     def get(self, request, event):
 359 |         # Serializing by hand because it's faster and we don't need
 360 |         # IDs or allDay
 361 |         rooms = {
 362 |             room.pk: [av.serialize(full=False) for av in room.full_availability]
 363 |             for room in request.event.rooms.visible().prefetch_related("availabilities")
 364 |         }
 365 |         talks = {
 366 |             talk_id: [av.serialize(full=False) for av in avails]
 367 |             for talk_id, avails in merged_speaker_availabilities(
 368 |                 request.event.wip_schedule
 369 |             ).items()
 370 |         }
 371 |         return JsonResponse({"talks": talks, "rooms": rooms})
