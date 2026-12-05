  74 | @conditional_cache_page(
  75 |     60,
  76 |     key_prefix=version_prefix,
  77 |     condition=is_public_and_versioned,
  78 |     server_timeout=5 * 60,
  79 |     headers={
  80 |         "Access-Control-Allow-Headers": "authorization,content-type",
  81 |         "Access-Control-Allow-Origin": "*",
  82 |     },
  83 | )
  84 | @csp_exempt()
  85 | def widget_data(request, event, version=None):
  86 |     # Caching this page is tricky: We need the user to occasionally
  87 |     # ask for new data, and we definitely need to give them new data on schedule
  88 |     # release. This is because some information can change at any time, not just
  89 |     # in a new schedule version (like talk titles, speaker info etc).
  90 |     # So we:
  91 |     #  - tell the user a relatively short cache time that is safe to completely
  92 |     #    ignore new data for (1 minute)
  93 |     #  - simultaneously build a server-side cache that is invalidated on schedule
  94 |     #    release (by using the schedule version as key prefix), and that we keep
  95 |     #    around for a longer time (5 minutes), and that will be used for all users
  96 |     #  - also save a checksum of this server-side cache, and hand it to the client
  97 |     #    as an eTag, so they can ask for new data without it being too expensive
  98 |     #    on the server side
  99 |     # All this can ONLY take place if the schedule *has* a version (never caching
 100 |     # the WIP schedule page), and if anonymous users can see the schedule.
 101 |     event = request.event
 102 |     if request.method == "OPTIONS":
 103 |         response = JsonResponse({})
 104 |         response["Access-Control-Allow-Origin"] = "*"
 105 |         response["Access-Control-Allow-Headers"] = "authorization,content-type"
 106 |         return response
 107 |     if not has_event_access_perm(request, "schedule.view_widget_schedule", event):
 108 |         raise Http404
 109 | 
 110 |     version = version or request.GET.get("v") or ""
 111 |     schedule = None
 112 |     if version and version == "wip":
 113 |         if not has_event_access_perm(request, "schedule.orga_view_schedule", event):
 114 |             raise Http404
 115 |         schedule = request.event.wip_schedule
 116 |     elif version:
 117 |         schedule = event.schedules.filter(version__iexact=version).first()
 118 | 
 119 |     schedule = schedule or event.current_schedule
 120 |     if not schedule:
 121 |         raise Http404
 122 | 
 123 |     result = build_widget_data(schedule, all_talks=not schedule.version)
 124 |     response = JsonResponse(result, encoder=I18nJSONEncoder)
 125 |     response["Access-Control-Allow-Headers"] = "authorization,content-type"
 126 |     response["Access-Control-Allow-Origin"] = "*"
 127 |     return response
