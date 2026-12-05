 144 |     @staticmethod
 145 |     def post(request, *args, **kwargs):
 146 |         store = SessionStore(request.POST.get("session"))
 147 | 
 148 |         try:
 149 |             data = store.load()
 150 |         except (
 151 |             SuspiciousOperation,
 152 |             KeyError,
 153 |         ):  # pragma: no cover -- requires corrupted/tampered session data
 154 |             raise PermissionDenied(phrases.base.back_try_again) from None
 155 | 
 156 |         key = f"pretalx_event_access_{request.event.pk}"
 157 |         parent = data.get(key)
 158 |         sparent = SessionStore(parent)
 159 | 
 160 |         try:
 161 |             parentdata = sparent.load()
 162 |         except (
 163 |             SuspiciousOperation,
 164 |             KeyError,
 165 |         ):  # pragma: no cover -- requires corrupted/tampered session data
 166 |             raise PermissionDenied(phrases.base.back_try_again) from None
 167 |         else:
 168 |             if f"child_session_{request.event.pk}" not in parentdata:
 169 |                 raise PermissionDenied(phrases.base.back_try_again)
 170 | 
 171 |         request.session[key] = parent
 172 |         url = request.event.urls.base
 173 |         if target := request.POST.get("target"):
 174 |             match target:
 175 |                 case "cfp":
 176 |                     url = request.event.cfp.urls.public
 177 |                 case "schedule":
 178 |                     url = request.event.urls.schedule
 179 |                 case "wip_schedule":
 180 |                     url = request.event.wip_schedule.urls.public
 181 |         return redirect(url)
