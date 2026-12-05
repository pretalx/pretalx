 121 | def get_event_access_user(request):
 122 |     # When events are on a custom domain, organisers are sent to it via
 123 |     # a child session so that they do not have to log in. We get the user
 124 |     # from the parent session to run permission checks.
 125 |     cached = getattr(request, "event_access_user", UNRESOLVED_EVENT_ACCESS)
 126 |     if cached is not UNRESOLVED_EVENT_ACCESS:
 127 |         return cached
 128 | 
 129 |     user = None
 130 |     # We only allow access to the public schedule pages to unauthenticated users.
 131 |     if (
 132 |         not request.user.is_authenticated
 133 |         and not getattr(request, "is_orga_url", False)
 134 |         and getattr(request.resolver_match, "view_name", None) in EVENT_ACCESS_VIEWS
 135 |         and (
 136 |             parent_session_key := request.session.get(
 137 |                 f"pretalx_event_access_{request.event.pk}"
 138 |             )
 139 |         )
 140 |     ):
 141 |         try:
 142 |             session_data = ReadOnlySessionData(SessionStore(parent_session_key).load())
 143 |             user = get_user(SimpleNamespace(session=session_data))
 144 |             assert_session_not_expired(session_data)  # apply timeouts
 145 |         except Exception:  # noqa: BLE001 -- any failure is valid here
 146 |             user = None
 147 |     if not (user and user.is_authenticated):
 148 |         user = None
 149 |     request.event_access_user = user
 150 |     return user
