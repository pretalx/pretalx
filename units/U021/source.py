  29 |     def _has_permission(self, view, obj, request):
  30 |         """
  31 |         We check multiple levels of permissions:
  32 |         - Is the auth token active in the first place (not expired)
  33 |         - Does the auth token have access to the event
  34 |         - Does the auth token have access to the endpoint (with the method used)
  35 |         - Does the user have the required additional object-level permissions
  36 |         """
  37 |         event = getattr(request, "event", None)
  38 |         if token := request.auth:
  39 |             if event:
  40 |                 if not token.all_events and event not in token.limit_events.all():
  41 |                     return False
  42 |                 # Reviewers can only access the API if they are allowed to see
  43 |                 # speaker names in this phase / by their team settings — otherwise
  44 |                 # we can’t guarantee that ?expand= lookups won’t leak
  45 |                 # non-anonymised information.
  46 |                 if is_only_reviewer(request.user, event) and not can_view_speaker_names(
  47 |                     request.user, event
  48 |                 ):
  49 |                     return False
  50 |             elif (
  51 |                 organiser := getattr(request, "organiser", None)
  52 |             ) and not token.all_events:
  53 |                 # Organiser-level endpoints can only be reached if the token
  54 |                 # covers all existing events, either implicitly via all_events
  55 |                 # or explicitly by listing them all.
  56 |                 # If an organiser has no events yet, only tokens valid for
  57 |                 # all_events can be used for organiser-level endpoints.
  58 |                 coverage = organiser.events.aggregate(
  59 |                     total=Count("pk"),
  60 |                     uncovered=Count("pk", filter=~Q(pk__in=token.limit_events.all())),
  61 |                 )
  62 |                 if not coverage["total"] or coverage["uncovered"]:
  63 |                     return False
  64 |             endpoint = getattr(view, "endpoint", None)
  65 |             if endpoint:
  66 |                 permission_action = "retrieve" if view.action == "log" else view.action
  67 |                 if not token.has_endpoint_permission(endpoint, permission_action):
  68 |                     return False
  69 | 
  70 |         if view.detail and not obj:
  71 |             # Early out as DRF will check permissions on detail endpoints twice,
  72 |             # once without an object passed and once with.
  73 |             return True
  74 | 
  75 |         permission_object = self.get_permission_object(
  76 |             view, obj, request, detail=view.detail
  77 |         )
  78 |         permission_map = getattr(view, "permission_map", None) or {}
  79 |         # The log endpoint should behave like the retrieve endpoint
  80 |         permission_action = "retrieve" if view.action == "log" else view.action
  81 |         permission_required = permission_map.get(permission_action)
  82 |         if not permission_required:
  83 |             model_action = MODEL_PERMISSION_MAP.get(permission_action, view.action)
  84 |             permission_required = view.queryset.model.get_perm(model_action)
  85 |         return request.user.has_perm(permission_required, permission_object)
