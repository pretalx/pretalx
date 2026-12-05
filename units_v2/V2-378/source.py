 218 | def annotate_requires_signup(queryset, target=None):
 219 |     if "_annotated_requires_signup" in queryset.query.annotations:
 220 |         return queryset
 221 |     prefix = f"{target}__" if target else ""
 222 |     return queryset.annotate(
 223 |         _annotated_requires_signup=Case(
 224 |             When(**{f"{prefix}attendee_signup_required": True}, then=Value(True)),
 225 |             When(**{f"{prefix}attendee_signup_required": False}, then=Value(False)),
 226 |             When(
 227 |                 **{f"{prefix}track__attendee_signup_required": True}, then=Value(True)
 228 |             ),
 229 |             When(
 230 |                 **{f"{prefix}submission_type__attendee_signup_required": True},
 231 |                 then=Value(True),
 232 |             ),
 233 |             default=Value(False),
 234 |             output_field=BooleanField(),
 235 |         )
 236 |     )
