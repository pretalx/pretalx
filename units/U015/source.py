  83 | @scopes_disabled()
  84 | def nav_typeahead(request):
  85 |     organiser = request.GET.get("organiser")
  86 |     query = json.dumps(str(request.GET.get("query", "")))[1:-1]
  87 |     page = 1
  88 |     with suppress(ValueError):
  89 |         page = int(request.GET.get("page", "1"))
  90 | 
  91 |     qs_events = (
  92 |         request.user.get_events_with_any_permission()
  93 |         .filter(
  94 |             Q(name__icontains=query)
  95 |             | Q(slug__icontains=query)
  96 |             | Q(custom_domain__icontains=query)
  97 |             | Q(organiser__name__icontains=query)
  98 |             | Q(organiser__slug__icontains=query)
  99 |         )
 100 |         .select_related("organiser")
 101 |         .order_by("-date_from")
 102 |     )
 103 | 
 104 |     if not query:
 105 |         events = []
 106 |         for event in qs_events[:6]:
 107 |             serialized = serialize_event(event)
 108 |             serialized.pop("exact", None)
 109 |             events.append(serialized)
 110 |         return JsonResponse(
 111 |             {
 112 |                 "results": events[:5],
 113 |                 "has_more_events": len(events) > 5,
 114 |                 "pagination": {"more": False},
 115 |             }
 116 |         )
 117 | 
 118 |     show_user = (
 119 |         request.user.email and query.lower() in request.user.email.lower()
 120 |     ) or (request.user.name and query.lower() in request.user.name.lower())
 121 | 
 122 |     qs_orga = (
 123 |         Organiser.objects.filter(
 124 |             pk__in=request.user.teams.values_list("organiser", flat=True)
 125 |         )
 126 |         .annotate(n_events=Count("events"))
 127 |         .order_by("-n_events")
 128 |     )
 129 |     if organiser and show_user:
 130 |         qs_orga = qs_orga.filter(
 131 |             Q(name__icontains=query) | Q(slug__icontains=query) | Q(pk=organiser)
 132 |         )
 133 |     else:
 134 |         qs_orga = qs_orga.filter(Q(name__icontains=query) | Q(slug__icontains=query))
 135 | 
 136 |     if organiser:
 137 |         organiser = qs_orga.filter(pk=organiser).first()
 138 | 
 139 |     qs_submissions = Submission.objects.none()
 140 |     qs_speakers = SpeakerProfile.objects.none()
 141 |     if len(query) >= 3:
 142 |         # Submission search is restricted to events the user can change
 143 |         # submissions on. Reviewer events are intentionally excluded, since
 144 |         # track-limited reviewers must not see submissions outside their
 145 |         # tracks and the typeahead does not filter by track.
 146 |         submission_events = request.user.get_events_for_permission(
 147 |             can_change_submissions=True
 148 |         )
 149 |         if submission_events:
 150 |             qs_submissions = (
 151 |                 Submission.objects.filter(
 152 |                     Q(title__icontains=query) | Q(code__istartswith=query),
 153 |                     event__in=submission_events,
 154 |                 )
 155 |                 .select_related("event")
 156 |                 .order_by()
 157 |             )
 158 | 
 159 |         # Speaker search uses the same access logic as the organiser-level
 160 |         # speaker list, which includes reviewer events when the user has
 161 |         # explicit speakerprofile listing permission and skips track-limited
 162 |         # reviewer teams. The helper returns a subquery-only queryset; we let
 163 |         # it embed lazily into ``event__in`` rather than evaluating it here.
 164 |         qs_speakers = (
 165 |             SpeakerProfile.objects.filter(
 166 |                 Q(effective_name__icontains=query)
 167 |                 | Q(effective_email__iexact=query)
 168 |                 | Q(user__code__istartswith=query)
 169 |                 | Q(code__istartswith=query),
 170 |                 event__in=speaker_access_events_for_user(user=request.user),
 171 |             )
 172 |             .annotate(
 173 |                 has_submission=Exists(
 174 |                     Submission.objects.filter(
 175 |                         event=OuterRef("event"), speakers=OuterRef("pk")
 176 |                     )
 177 |                 )
 178 |             )
 179 |             .filter(has_submission=True)
 180 |             .select_related("event", "user")
 181 |             .order_by()
 182 |         )
 183 | 
 184 |     qs_users = User.objects.none()
 185 |     if request.user.is_administrator:
 186 |         qs_users = User.objects.filter(
 187 |             Q(name__icontains=query)
 188 |             | Q(email__icontains=query)
 189 |             | Q(code__istartswith=query)
 190 |         ).order_by("email")
 191 | 
 192 |     pagesize = 20
 193 |     offset = (page - 1) * pagesize
 194 |     results = (
 195 |         ([serialize_user(request.user)] if show_user else [])
 196 |         + [serialize_orga(e, query) for e in qs_orga[offset : offset + pagesize]]
 197 |         + [serialize_event(e, query) for e in qs_events[offset : offset + pagesize]]
 198 |         + [
 199 |             serialize_submission(e, query)
 200 |             for e in qs_submissions[offset : offset + pagesize]
 201 |         ]
 202 |         + [serialize_admin_user(e, query) for e in qs_users[offset : offset + pagesize]]
 203 |         + [serialize_speaker(e, query) for e in qs_speakers[offset : offset + pagesize]]
 204 |     )
 205 | 
 206 |     if show_user and organiser:
 207 |         current_organiser = serialize_orga(organiser, query)
 208 |         if current_organiser in results:
 209 |             results.remove(current_organiser)
 210 |         results.insert(1, current_organiser)
 211 | 
 212 |     results.sort(key=lambda result: not result.get("exact"))
 213 |     for result in results:
 214 |         result.pop("exact", None)
 215 | 
 216 |     total = (
 217 |         qs_orga.count()
 218 |         + qs_events.count()
 219 |         + qs_submissions.count()
 220 |         + qs_users.count()
 221 |         + qs_speakers.count()
 222 |     )
 223 |     doc = {"results": results, "pagination": {"more": total >= (offset + pagesize)}}
 224 |     return JsonResponse(doc)
