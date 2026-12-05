 324 | def annotate_assigned_reviews(queryset, event, user):
 325 |     if "is_assigned" in queryset.query.annotations:
 326 |         return queryset
 327 |     assigned = user.assigned_reviews.filter(event=event, pk=OuterRef("pk"))
 328 |     return queryset.annotate(is_assigned=Exists(Subquery(assigned)))
