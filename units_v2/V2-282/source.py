 153 | def has_event_access_perm(request, permission, obj):
 154 |     if request.user.has_perm(permission, obj):
 155 |         return True
 156 |     user = get_event_access_user(request)
 157 |     return bool(user and user.has_perm(permission, obj))
